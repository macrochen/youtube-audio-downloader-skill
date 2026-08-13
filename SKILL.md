---
name: youtube-audio-downloader-skill
description: YouTube 有声书/音频提取技能，智能识别单集和播放列表，自动下载并转换为 MP3。
---

# YouTube Audio Downloader Skill

这是一个专用于从 YouTube 提取有声书、播客或其他音频资源的技能。它可以智能识别你提供的是单个视频，还是一个包含多个章节的播放列表（Playlist），并将其批量下载、提取为 MP3 格式。

## 触发条件

当用户提供 YouTube 链接、B站链接或包含多个视频信息的 JSON 时，并表示需要：
- 下载有声书
- 提取音频/MP3
- 下载播放列表中的音频
- 下载 YouTube/B站 播客
- 批量下载提供的 JSON 视频列表

关键词包括：「下载有声书」「提取MP3」「下载这个播放列表」「youtube 提取音频」「批量下载」等。

## 执行流程

1. 确认输入是视频链接（支持 YouTube, B站 等）或 JSON 字符串/文件。
2. 在该 skill 目录下激活虚拟环境。
3. 执行 `python scripts/download.py "<URL_或_JSON>"` 脚本。
4. 脚本会检查是否安装了 `ffmpeg`（需要依赖它进行 MP3 转换）。
5. 脚本自动识别：
   - 如果是播放列表，会在输出目录下新建一个以播放列表命名的文件夹，并带上章节序号下载，例如 `1 - 第一章.mp3`。
   - 如果是单集视频，会在输出目录的 `Single_Audios` 文件夹下直接下载该 MP3。
6. 下载结果会自动保存到 `~/outputs/youtube-audio-downloader-skill/<yyyy-mm-dd-audiobooks>/` 目录中。

## 依赖与环境

执行前需保证该 Skill 目录下有 `.venv` 虚拟环境，并已安装 `yt-dlp`。
系统层面需要安装 `ffmpeg` (Mac 可通过 `brew install ffmpeg` 安装)。

执行命令示例：
```bash
source ~/.agents/skills/youtube-audio-downloader-skill/.venv/bin/activate
python ~/.agents/skills/youtube-audio-downloader-skill/scripts/download.py "https://www.youtube.com/playlist?list=PLZsV9FE7NStompZK39FEYbkuJuGz7xyr5"
```
