#!/usr/bin/env python3
"""Optional publisher convenience: create a draft, upload, then publish.
Requires gh CLI authenticated as repository maintainer. Dry run by default.
"""
import argparse, hashlib, re, subprocess
from pathlib import Path
REPO="bacue123/EchoWisp"
def run(*args):
    subprocess.run(["gh",*args],check=True)
def main():
    p=argparse.ArgumentParser()
    p.add_argument("tag");p.add_argument("folder",type=Path)
    p.add_argument("--notes",required=True,type=Path)
    p.add_argument("--target",default="main",help="Existing branch or commit for a new tag")
    p.add_argument("--publish",action="store_true")
    a=p.parse_args()
    m=re.fullmatch(r"(v|setup-v)(\d+\.\d+\.\d+)",a.tag)
    if not m:raise SystemExit("Use v0.25.0 or setup-v1.2.0.")
    kind,v=m.groups()
    names=([f"EchoWisp_Bundle_v{v}_Windows_x64.zip",f"EchoWisp_Addon_v{v}.zip"] if kind=="v"
           else [f"EchoWisp_Setup_v{v}_Windows_x64.zip",f"EchoWisp_Setup_Source_v{v}.zip"])
    assets=[]
    for name in names:
        f=a.folder/name;s=a.folder/(name+".sha256")
        if not f.is_file() or not s.is_file():raise SystemExit("Missing "+name+" or checksum")
        sha=s.read_text("utf-8-sig").split()[0]
        if hashlib.sha256(f.read_bytes()).hexdigest()!=sha.lower():raise SystemExit("Checksum mismatch: "+name)
        assets.extend([str(f.resolve()),str(s.resolve())])
    if not a.notes.is_file():raise SystemExit("Notes file not found.")
    print("Release:",a.tag,"\nAssets:",*assets,sep="\n")
    if not a.publish:
        print("Dry run only. Add --publish to create and publish.");return
    # gh fails rather than overwrites if the release already exists.
    subprocess.run(["gh","release","create",a.tag,*assets,"--repo",REPO,"--draft",
                    "--target",a.target,"--title",("随境 EchoWisp "+v if kind=="v" else "随境安装助手 "+v),
                    "--notes-file",str(a.notes.resolve())],check=True)
    run("release","edit",a.tag,"--repo",REPO,"--draft=false")
    print("GitHub published. The GitCode sync workflow will run if configured.")
if __name__=="__main__":main()
