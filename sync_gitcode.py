#!/usr/bin/env python3
"""Copy immutable EchoWisp GitHub Release assets to the official GitCode repo.
No token in source or logs. Never deletes/overwrites an existing asset or tag.
"""
import argparse, hashlib, json, os, re, subprocess, tempfile, time
from pathlib import Path
from urllib.parse import quote, urlencode, urlsplit
from urllib.request import Request, build_opener, HTTPRedirectHandler
from urllib.error import HTTPError, URLError

GH="bacue123/EchoWisp"
GC="bacue/EchoWisp"
API="https://api.gitcode.com/api/v5/repos/"+GC
TAG=re.compile(r"(v|setup-v|installer-v)(\d+\.\d+\.\d+)")
ASSET=re.compile(r"EchoWisp_(?:(?:Bundle_v\d+\.\d+\.\d+_Windows_x64|Addon_v\d+\.\d+\.\d+|Setup_v\d+\.\d+\.\d+_Windows_x64|Setup_Source_v\d+\.\d+\.\d+|Source_v\d+\.\d+\.\d+)\.zip(?:\.sha256)?|latest-split\.json)")
MAX=128*1024*1024
class Fail(Exception):pass
class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*a,**k):return None
def api(path,method="GET",data=None,query=None,missing=False):
    token=os.environ.get("GITCODE_TOKEN")
    if not token:raise Fail("Missing GITCODE_TOKEN repository Actions secret.")
    url=API+path+("?" + urlencode(query) if query else "")
    req=Request(url,data=json.dumps(data).encode() if data is not None else None,
       headers={"Authorization":"Bearer "+token,"Accept":"application/json","Content-Type":"application/json"},method=method)
    try:
        with build_opener(NoRedirect()).open(req,timeout=40) as r:
            return json.loads(r.read(4*1024*1024))
    except HTTPError as e:
        if missing and e.code==404:return None
        raise Fail(f"GitCode API {method} {path}: HTTP {e.code}") from None
    except (OSError,ValueError):raise Fail("GitCode API unreadable/unreachable.") from None
def gh(*args):
    # gh receives its read-only token from GH_TOKEN.
    r=subprocess.run(["gh",*args],capture_output=True,text=True,timeout=120)
    if r.returncode:raise Fail("GitHub CLI failed: "+args[0])
    return r.stdout
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def sha_value(v):return str(v or "").removeprefix("sha256:").lower()
def names_for(tag,release):
    m=TAG.fullmatch(tag)
    if not m:raise Fail("Unsupported tag format; use v0.25.0 or setup-v1.2.0.")
    prefix,v=m.groups()
    names=[a["name"] for a in release["assets"] if ASSET.fullmatch(a.get("name",""))]
    if len(names)!=len(set(names)):raise Fail("Duplicate asset name.")
    if prefix=="v":
        required=["EchoWisp_Bundle_v"+v+"_Windows_x64.zip","EchoWisp_Addon_v"+v+".zip"]
    else:required=["EchoWisp_Setup_v"+v+"_Windows_x64.zip"]
    for n in required:
        if n not in names or n+".sha256" not in names:raise Fail("Missing asset/checksum: "+n)
    for n in names:
        if n.endswith(".zip") and n+".sha256" not in names:raise Fail("Missing checksum: "+n)
    return names
def wait_tag(tag,sha):
    # No force push, no creation based on default branch, no access token in Git URLs.
    for attempt in range(13):
        r=subprocess.run(["git","ls-remote","https://gitcode.com/"+GC+".git","refs/tags/"+tag,"refs/tags/"+tag+"^{}"],
                         capture_output=True,text=True,timeout=30,env={**os.environ,"GIT_TERMINAL_PROMPT":"0"})
        if r.returncode==0:
            refs={line.split()[1]:line.split()[0] for line in r.stdout.splitlines() if len(line.split())==2}
            got=refs.get("refs/tags/"+tag+"^{}") or refs.get("refs/tags/"+tag)
            if got:
                if got!=sha:raise Fail("GitCode tag points to a different commit; stopped.")
                return
        if attempt<12:
            print("Waiting for GitCode pull mirror tag…",flush=True);time.sleep(10)
    raise Fail("Tag not synchronized; click GitCode '立即同步' then rerun this workflow.")
def public_download(tag,name):
    # No authorization sent to public storage. Redirect targets must be HTTPS.
    url=API+"/releases/"+quote(tag,safe="")+"/attach_files/"+quote(name,safe="")+"/download"
    class PublicRedirect(HTTPRedirectHandler):
        def redirect_request(self,req,fp,code,msg,headers,newurl):
            if urlsplit(newurl).scheme!="https":raise Fail("Non-HTTPS asset redirect.")
            return super().redirect_request(req,fp,code,msg,headers,newurl)
    try:
        with build_opener(PublicRedirect()).open(Request(url,headers={"User-Agent":"EchoWispMirror/1"}),timeout=60) as r:
            data=r.read(MAX+1)
            if len(data)>MAX:raise Fail("Asset too large.")
            return hashlib.sha256(data).hexdigest(),len(data)
    except (OSError,ValueError):raise Fail("Public asset download verification failed: "+name) from None
def upload(tag,p):
    res=api("/releases/"+tag+"/upload_url",query={"file_name":p.name})
    url=res.get("url","");u=urlsplit(url);host=u.hostname or ""
    if u.scheme!="https" or u.username or u.password or u.port not in (None,443) or not (
        host.endswith(".gitcode.com") or host.endswith(".gitcode.net") or
        host.endswith(".myhuaweicloud.com") and (".obs." in host or host.startswith("obs."))):
        raise Fail("Unexpected GitCode upload destination; check official API.")
    headers=res.get("headers")
    if not isinstance(headers,dict):raise Fail("Missing GitCode upload headers.")
    # Only signed storage headers; NEVER the GitCode API token.
    allowed={"x-obs-meta-project-id","x-obs-acl","x-obs-callback","content-type"}
    headers={k:v for k,v in headers.items() if k.lower() in allowed}
    if {k.lower() for k in headers}!=allowed:raise Fail("Missing required OBS upload headers.")
    try:
        req=Request(url,data=p.read_bytes(),headers=headers,method="PUT")
        with build_opener(NoRedirect()).open(req,timeout=120) as r:r.read(1024)
    except HTTPError as e:raise Fail(f"Storage upload failed: HTTP {e.code}") from None
    except OSError:raise Fail("Storage upload failed.") from None
def verify_local(paths):
    for n,p in paths.items():
        if p.stat().st_size>MAX:raise Fail("Asset exceeds size limit: "+n)
        if n.endswith(".zip"):
            side=paths[n+".sha256"].read_text("utf-8-sig").split()
            if not side or side[0].lower()!=digest(p):raise Fail("GitHub checksum mismatch: "+n)
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("tag")
    parser.add_argument("--dry-run",action="store_true",help="Read GitHub metadata only; no writes.")
    a=parser.parse_args()
    if not TAG.fullmatch(a.tag):raise Fail("Unsupported tag.")
    tag=a.tag
    rel=json.loads(gh("release","view",tag,"--repo",GH,"--json","tagName,name,body,isDraft,isPrerelease,assets"))
    if rel["tagName"]!=tag or rel["isDraft"]:raise Fail("Release must be published.")
    names=names_for(tag,rel)
    print("Assets:",", ".join(names))
    if a.dry_run:return
    sha=gh("api","repos/"+GH+"/commits/"+tag,"--jq",".sha").strip()
    if not re.fullmatch(r"[0-9a-f]{40}",sha):raise Fail("Unexpected GitHub commit SHA.")
    wait_tag(tag,sha)
    with tempfile.TemporaryDirectory() as d:
        paths={}
        for n in names:
            gh("release","download",tag,"--repo",GH,"--pattern",n,"--dir",d)
            paths[n]=Path(d)/n
        verify_local(paths)
        current=api("/releases/"+tag,missing=True)
        if current is None:
            api("/releases","POST",data={"tag_name":tag,"name":rel["name"] or tag,"body":rel["body"] or "",
                  "target_commitish":sha,"release_status":"pre" if rel["isPrerelease"] else "latest"})
        # Publish checksum last so the installer won't select incomplete packages.
        for name in sorted(names,key=lambda n:(n.endswith(".sha256"),n)):
            p=paths[name];want=(digest(p),p.stat().st_size)
            current=api("/releases/"+tag)
            existing=next((x for x in current.get("assets",[]) if x.get("name")==name),None)
            if existing:
                if public_download(tag,name)!=want:raise Fail("Existing GitCode asset differs; no overwrite: "+name)
                print("Already verified:",name);continue
            upload(tag,p)
            for attempt in range(12):
                current=api("/releases/"+tag)
                if any(x.get("name")==name for x in current.get("assets",[])):break
                time.sleep(5)
            else:raise Fail("Upload not visible yet; rerun after checking GitCode.")
            if public_download(tag,name)!=want:raise Fail("Uploaded asset verification mismatch: "+name)
            print("Verified:",name)
    print("GitCode release verified:",tag)
if __name__=="__main__":
    try:main()
    except (Fail,KeyError,ValueError,OSError,subprocess.TimeoutExpired) as e:
        # Never print URLs that may contain presigned credentials or exception bodies.
        print(str(e) if isinstance(e,Fail) else "Release synchronization failed; inspect repository settings.",flush=True)
        raise SystemExit(1)
