<p align="center">
  <img src="./EchoWisp.png" alt="随境 EchoWisp" width="104">
</p>

<h1 align="center">随境 · EchoWisp</h1>

<p align="center"><strong>让音乐成为艾泽拉斯旅途的一部分。</strong></p>

<p align="center">面向魔兽世界无限的沉浸式音乐辅助工具<br>
空间歌词 · 动态环境音效 · 游戏内音乐控制</p>

<p align="center">
  <a href="https://api.gitcode.com/api/v5/repos/bacue/EchoWisp/releases/setup-v1.2.1/attach_files/EchoWisp_Setup_v1.2.1_Windows_x64.exe/download"><strong>下载安装助手（国内）</strong></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/bacue123/EchoWisp/releases/download/setup-v1.2.1/EchoWisp_Setup_v1.2.1_Windows_x64.exe"><strong>下载安装助手（GitHub）</strong></a>
  &nbsp;·&nbsp;
  <a href="https://github.com/bacue123/EchoWisp/releases">版本发布</a>
  &nbsp;·&nbsp;
  <a href="https://github.com/bacue123/EchoWisp/issues">问题反馈</a>
</p>

---

## 关于随境

随境是一款为魔兽世界无限开发的个人音乐辅助工具。在骑马穿过原野、走进洞穴、潜入水中时，音乐可以随游戏环境改变听感，歌词也不再只是一条固定在屏幕上的字幕，而是以具有空间位置感的形式出现在角色附近。

项目的初衷是将 Minecraft 模组 [DangoMusic](https://github.com/Sorihiko/DangoMusic) 带来的沉浸式音乐体验，重新设计成适合魔兽世界的方案。随境由游戏内插件与 Windows 本地播放器组成，针对魔兽世界独立的角色朝向、自由镜头以及插件 API 限制实现了自己的交互与歌词投影系统。

## 核心功能

### 空间歌词

- 将歌词锚定在估计的世界坐标中，随角色移动和镜头变化投影到屏幕。
- 支持自由环视、跑动、骑乘和飞行时的歌词位置估计；在画面边缘自然裁切。
- 支持逐字出现、原文与翻译双层显示、轻微摆动和透视变化。
- 切歌或播放定位后自动同步歌词；缺少逐字时间戳时使用估算节奏。
- 可独立开关歌词、翻译及动态效果。

### 动态环境音效

| 游戏场景 | 音乐效果 |
| --- | --- |
| 室外 | 接近普通音乐播放的听感 |
| 室内 / 洞穴 | 增加空间反射和混响 |
| 水下 | 衰减高频，保留适量低频，营造被水包裹的听感 |

音效随环境平滑过渡，并可独立调整强度或关闭。音效仅作用于随境内置播放器，不改变游戏声音或系统整体音量。

### 游戏内音乐控制

- 支持网易云音乐扫码登录、个人歌单、收藏歌单、红心歌单和歌曲搜索。
- 支持上一首、下一首、顺序播放、单曲循环和随机播放。
- 支持播放进度查看、定位与音量滑块；低音量段可进行 0.1% 微调。
- 自动按歌曲 ID 获取歌词，支持本地歌词及游戏内重新查询。
- 登录后，可在游戏中完成日常播放操作，无需每次切换到音乐网页。
- 有正式新版时，在游戏画面左下角显示一次更新提醒；不自动下载、不打断操作。

## 下载与安装

**适用环境：Windows x64 · 魔兽世界无限。** 当前为公开测试阶段，建议使用全屏窗口化模式。

### 只下载一个文件就够了

> **普通玩家只需下载 `EchoWisp_Setup_v1.2.1_Windows_x64.exe`，无需下载插件 ZIP、源码、SHA-256 或其他附件。**
>
> 安装助手会自动检查并安装最新的随境插件与播放器，也会检查自身更新。无需安装 Python，无需手动复制文件。

| 下载入口 | 说明 |
| --- | --- |
| [国内下载 · 安装助手 EXE](https://api.gitcode.com/api/v5/repos/bacue/EchoWisp/releases/setup-v1.2.1/attach_files/EchoWisp_Setup_v1.2.1_Windows_x64.exe/download) | 推荐国内玩家使用 GitCode |
| [GitHub 下载 · 安装助手 EXE](https://github.com/bacue123/EchoWisp/releases/download/setup-v1.2.1/EchoWisp_Setup_v1.2.1_Windows_x64.exe) | 备用下载 |
| [国内发布页](https://gitcode.com/bacue/EchoWisp/releases) / [GitHub 发布页](https://github.com/bacue123/EchoWisp/releases) | 查看更新记录或离线安装包 |

### 使用安装助手（推荐）

1. 下载上述 Windows x64 EXE，放在有写权限的普通文件夹中，直接双击运行（无需解压）。
2. 完全退出魔兽世界，选择实际游玩的魔兽世界客户端目录。
3. 点击「安装 / 更新」，按提示完成操作。
4. 进入游戏，启用 **EchoWisp Lens** 插件；点击左上角「启动随境」，或输入 `/ewc` 打开面板。
5. 首次使用时，通过网易云音乐 App 扫描二维码并确认登录。

已有随境的玩家不需要先卸载。安装助手会迁移旧版文件、备份并保留账号、设置与本地歌词。通过插件管理器安装的纯插件可继续由该管理器维护。启用游戏内启动功能后，会注册当前用户的 Windows 登录启动项，可随时关闭。

安装助手优先尝试 GitCode，并同时查询 GitHub；网络失败时，可下载完整 Bundle ZIP，在安装助手中选择本地安装。发现新的安装助手版本时，确认更新即可替换并重启。

### CurseForge / 第三方插件管理器用户

纯插件包只含游戏内 Lua 插件，不包含 Windows 播放器。首次点击「启动随境」时，如尚未安装独立播放器，将提示下载地址。运行安装助手即可补齐播放器；纯插件仍由原管理器更新。

### 其他附件（仅高级用途）

- `EchoWisp_Setup_v1.2.1_Windows_x64.zip`：自动更新使用的压缩包，或无法直接下载 EXE 时的备用入口。
- `EchoWisp_Bundle_v0.25.1_Windows_x64.zip`：完整离线安装包，交由安装助手安装。
- `EchoWisp_Addon_v0.25.1.zip`：纯游戏插件（不含播放器）。
- `*.sha256`：完整性校验文件，由安装助手自动读取；普通玩家无需手动下载。
- `*Source*.zip`、Source code (zip/tar.gz)：源码，仅供开发或查看。

## 使用说明与限制

- 魔兽插件与本地播放器协同工作：插件提供游戏环境及交互参考信号，Windows 播放器负责音乐解码、处理和透明歌词显示。
- “3D 空间歌词”由本地透明图层进行估计投影，并非直接在魔兽世界的 3D 渲染管线内绘制。因此镜头碰撞、受限地图或特殊镜头插件可能导致投影误差，部分录像软件也可能无法录到歌词。
- 隐藏游戏 UI 后，若客户端同时屏蔽参考信号，实时位置和环境跟随可能暂时失效，恢复 UI 后可重新同步。
- 网易云音乐采用非官方接入；可播放曲目、歌词和音质取决于音乐平台的接口、授权和账号权限，可能与官方客户端不一致。
- 首次建议从较低的音量开始。若遇到异常，可关闭环境跟随、重新校准镜头或关闭歌词层。
- 游戏退出后，联动的播放器会尝试自动关闭；启用的轻量启动器仍可等待下一次启动，可通过设置停用。

## 致谢与开源许可

特别感谢 **Sorihiko** 及 [DangoMusic](https://github.com/Sorihiko/DangoMusic) 的贡献者。

DangoMusic 是面向 Minecraft 的音乐播放器与空间歌词模组，也是随境最初的设计灵感来源。随境的部分音乐账号与请求逻辑（`app/MusicSession.py`）及环境音效处理链（`native/environment.h`，改编自 `EnvironmentAudio.kt`）参考并改编自该项目。

DangoMusic 采用 [GNU General Public License v3.0（GPL-3.0）](https://www.gnu.org/licenses/gpl-3.0.html)。随境中源自 DangoMusic 的改编部分按 GPL-3.0 提供，保留原项目署名及相关许可说明。插件发行包中包含 `DangoMusic-GPL-3.0.txt`、Lua、Python、原生代码与测试文件，以及第三方依赖各自的许可证；请参阅发行包内的说明。

随境是针对魔兽世界开发的独立项目，并非 DangoMusic 官方移植，也不代表网易云音乐、暴雪娱乐或魔兽世界的官方产品。

## 问题反馈

欢迎在 [GitHub Issues](https://github.com/bacue123/EchoWisp/issues) 中反馈问题或提出新功能建议。

请尽量提供插件版本、安装助手版本、使用场景、可复现步骤及必要的错误提示或截图。提交前请遮挡账号、登录二维码、Token 等敏感信息。

## 声明

本项目用于个人学习、交流与游戏音乐体验。音乐及歌词的权利归相应平台和权利人所有；请遵守音乐平台与游戏的相关使用规则，仅使用本人有权享用的音乐资源。本项目不提供音乐内容下载、会员或版权限制绕过服务。

