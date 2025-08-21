import os
import sys
import json
from yt_dlp import YoutubeDL

CONFIG_FILE = "config.json"

# Tkinter 로그창 연동
log_text_widget = None
download_path = os.path.join(os.getcwd(), "downloads")

def set_text_widget(widget):
    global log_text_widget
    log_text_widget = widget

def log_message(msg):
    if log_text_widget:
        log_text_widget.insert('end', msg + "\n")
        log_text_widget.see('end')
    else:
        print(msg)

log_message.set_text_widget = set_text_widget

# stdout / stderr 리디렉션
class ConsoleRedirect:
    def write(self, msg):
        if msg.strip():
            log_message(msg.strip())
    def flush(self):
        pass

sys.stdout = ConsoleRedirect()
sys.stderr = ConsoleRedirect()

# config.json에서 경로 읽기
def load_download_path():
    global download_path
    if os.path.exists(CONFIG_FILE):
        try:
            with open(CONFIG_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
                download_path = data.get("download_path", download_path)
        except:
            pass

# config.json에 경로 저장
def save_download_path(path):
    global download_path
    download_path = path
    try:
        with open(CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump({"download_path": path}, f, ensure_ascii=False, indent=2)
    except Exception as e:
        log_message(f"설정 저장 오류: {e}")

def set_download_path(path):
    save_download_path(path)

# 다운로드 함수
def progress_hook(d):
    if d['status'] == 'downloading':
        log_message(f"다운로드 중: {d['_percent_str'].strip()} - {d['_eta_str'].strip()}")
    elif d['status'] == 'finished':
        log_message("다운로드 완료, 변환 중...")

def download_video(url):
    os.makedirs(download_path, exist_ok=True)
    ydl_opts = {
        'outtmpl': os.path.join(download_path, '%(title)s.%(ext)s'),
        'progress_hooks': [progress_hook],
        'quiet': False,
        'no_warnings': False
    }
    try:
        with YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        log_message("다운로드 완료!")
    except Exception as e:
        log_message(f"오류 발생: {e}")

# 프로그램 시작 시 config 읽기
load_download_path()
