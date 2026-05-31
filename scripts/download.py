import sys
import os
import yt_dlp
import shutil
from datetime import datetime

def check_ffmpeg():
    if shutil.which("ffmpeg") is None:
        print("警告: 未检测到 ffmpeg。")
        print("yt-dlp 提取并转换为 MP3 需要 ffmpeg。")
        print("请在 Mac 上使用以下命令安装: brew install ffmpeg")
        print("之后再次运行本脚本。\n")
        sys.exit(1)

def download_audio(url):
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
    
    print("=" * 50)
    print(f"正在准备下载: {url}")
    print(f"输出目录: {base_output_dir}")
    print("=" * 50)
    
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
        
    print("\n✅ 下载完成！")
    print(f"文件已保存至: {base_output_dir}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python download.py <youtube_url>")
        sys.exit(1)
    
    url = sys.argv[1]
    download_audio(url)
