# YouTube Audio Downloader Skill

这是一个便捷的 YouTube 声音提取工具，能够根据传入的链接智能判断是单集视频还是播放列表，将其高质量提取为 MP3 格式。特别适合用于下载 YouTube 上的有声书（Audiobooks）、连载播客或音乐合集。

## 功能特性

- **智能识别**：传入带有 `list=` 的链接时自动识别为播放列表并进行批量下载。
- **自动序号**：播放列表内的音频会自动打上序号前缀（如 `1 - 章节一.mp3`），避免有声书乱序。
- **最佳音质**：自动抓取 YouTube 上的最高音质音频流，并转换为 192kbps MP3。
- **隔离环境**：遵循独立虚拟环境规范，不污染系统 Python 环境。

## 安装与初始化

第一次使用前，需初始化独立的虚拟环境并安装依赖：

```bash
cd ~/.agents/skills/youtube-audio-downloader-skill
python -m venv .venv
source .venv/bin/activate
pip install -r scripts/requirements.txt
```

> **注意**：本脚本依赖 `ffmpeg` 进行音频提取和 MP3 转换。如果你使用的是 macOS，请确保已通过 Homebrew 安装：
> `brew install ffmpeg`

## 典型用法

激活虚拟环境后，使用 `scripts/download.py` 传入你的 YouTube 链接：

```bash
source ~/.agents/skills/youtube-audio-downloader-skill/.venv/bin/activate

# 下载播放列表 (整个有声书)
python scripts/download.py "https://www.youtube.com/playlist?list=PLZsV9FE7NStompZK39FEYbkuJuGz7xyr5"

# 下载属于播放列表的单个视频 (脚本会根据链接中的 list= 自动下载整个列表，如只想下载单集请移除链接中的 &list=...)
python scripts/download.py "https://www.youtube.com/watch?v=PETG3PdeXfk&list=PLZsV9FE7NStompZK39FEYbkuJuGz7xyr5"
```

## 输出路径

所有下载文件会按规范自动保存至：
`~/outputs/youtube-audio-downloader-skill/<yyyy-mm-dd-audiobooks>/`

- 播放列表：会自动建立对应标题的子文件夹。
- 单个音频：会保存在 `Single_Audios/` 子文件夹中。
