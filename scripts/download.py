import sys
import os
import yt_dlp
import shutil
import json
from datetime import datetime

def check_ffmpeg():
    if shutil.which("ffmpeg") is None:
        print("警告: 未检测到 ffmpeg。")
        print("yt-dlp 提取并转换为 MP3 需要 ffmpeg。")
        print("请在 Mac 上使用以下命令安装: brew install ffmpeg")
        print("之后再次运行本脚本。\n")
        sys.exit(1)

def download_audio(urls):
    if isinstance(urls, str):
        urls = [urls]
    check_ffmpeg()
    
    # 按照规范，输出到 ~/outputs/<skill-name>/<yyyy-mm-dd-描述>/
    date_str = datetime.now().strftime("%Y-%m-%d")
    base_output_dir = os.path.expanduser(f"~/outputs/youtube-audio-downloader-skill/{date_str}-audiobooks")
    
    class MyLogger:
        def debug(self, msg):
            if msg.startswith('[debug] '):
                pass
            else:
                self.info(msg)
        def info(self, msg):
            print(msg)
        def warning(self, msg):
            print(msg)
        def error(self, msg):
            print(msg)
            
    ydl_opts = {
        'format': 'bestaudio/best',
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
        # 智能匹配路径：如果是播放列表，放入以播放列表命名的文件夹；如果是单集，放入 "Single_Audios" 文件夹。
        # 播放列表的单集会自动加上序号前缀，如 "1 - 标题.mp3"
        'outtmpl': os.path.join(base_output_dir, '%(playlist_title|Single_Audios)s', '%(playlist_index&{} - |)s%(title)s.%(ext)s'),
        'noplaylist': False, # 允许下载整个列表
        'logger': MyLogger(),
        'ignoreerrors': True, # 遇到列表中不可用视频时跳过
        'download_archive': os.path.expanduser('~/.agents/skills/youtube-audio-downloader-skill/download_archive.txt'), # 记录已下载文件，支持断点续传和跳过已下载
    }
    
    # 自动加载 Cookie 支持（解决 B 站 412 等防爬机制）
    cookie_file = os.path.expanduser('~/.agents/skills/youtube-audio-downloader-skill/cookies.txt')
    if os.path.exists(cookie_file):
        ydl_opts['cookiefile'] = cookie_file
        print(f"✅ 检测到 cookies.txt，已自动加载")
    
    print("=" * 50)
    print(f"正在准备下载，共 {len(urls)} 个链接")
    print(f"输出目录: {base_output_dir}")
    print("=" * 50)
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download(urls)
        
    print("\n✅ 下载完成！")
    print(f"文件已保存至: {base_output_dir}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python download.py <youtube_url_or_json>")
        sys.exit(1)
    
    arg = sys.argv[1]
    
    # 尝试解析 JSON 格式 (直接传入 JSON 字符串)
    if arg.strip().startswith('['):
        try:
            data = json.loads(arg)
            urls = [item['url'] for item in data if 'url' in item]
        except json.JSONDecodeError:
            urls = [arg]
    # 尝试解析 JSON 文件路径
    elif arg.endswith('.json') and os.path.exists(arg):
        try:
            with open(arg, 'r', encoding='utf-8') as f:
                data = json.load(f)
                urls = [item['url'] for item in data if 'url' in item]
        except Exception as e:
            print(f"读取 JSON 文件失败: {e}")
            urls = [arg]
    else:
        urls = [arg]
        
    if not urls:
        print("未找到有效的下载链接。")
        sys.exit(1)
        
    download_audio(urls)
