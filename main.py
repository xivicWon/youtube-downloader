import tkinter as tk
from tkinter.scrolledtext import ScrolledText
from tkinter import filedialog
import threading
from core import download_video, log_message, set_download_path, download_path

def select_folder():
    folder = filedialog.askdirectory(initialdir=download_path)
    if folder:
        set_download_path(folder)
        path_var.set(f"다운로드 경로: {folder}")
        log_message(f"다운로드 경로 설정: {folder}")

def on_submit():
    url = entry.get().strip()
    if not url:
        log_message("URL을 입력하세요.")
        return
    log_message(f"다운로드 시작: {url}")
    entry.delete(0, tk.END)
    threading.Thread(target=download_video, args=(url,), daemon=True).start()

def on_exit():
    root.destroy()

# ----------------- GUI -----------------

def show_entry_menu(event):
    entry_menu.tk_popup(event.x_root, event.y_root)
    
def paste_from_clipboard(event=None):
    try:
        text = root.clipboard_get()
        entry.insert("insert", text)
    except:
        pass
    return "break"  # 이벤트 중복 방지


root = tk.Tk()
root.title("YouTube Downloader")

# 현재 경로 표시
path_var = tk.StringVar()
path_var.set(f"다운로드 경로: {download_path}")
path_label = tk.Label(root, textvariable=path_var)
path_label.pack(padx=10, pady=5)

# 입력창
entry = tk.Entry(root, width=50)
entry.pack(padx=10, pady=5)
entry.bind("<Return>", lambda event: on_submit())

# ----------------- 한글/영문 키보드 호환 붙여넣기 -----------------
# Windows / Linux Ctrl
entry.bind('<Control-c>', lambda e: entry.event_generate('<<Copy>>'), "break")
entry.bind('<Control-C>', lambda e: entry.event_generate('<<Copy>>'), "break")
entry.bind('<Control-x>', lambda e: entry.event_generate('<<Cut>>'), "break")
entry.bind('<Control-X>', lambda e: entry.event_generate('<<Cut>>'), "break")
entry.bind('<Control-v>', paste_from_clipboard)
entry.bind('<Control-V>', paste_from_clipboard)

# macOS Command
entry.bind('<Command-c>', lambda e: entry.event_generate('<<Copy>>'), "break")
entry.bind('<Command-x>', lambda e: entry.event_generate('<<Cut>>'), "break")
entry.bind('<Command-v>', paste_from_clipboard)

# 오른쪽 클릭 메뉴
entry_menu = tk.Menu(root, tearoff=0)
entry_menu.add_command(label="Cut", command=lambda: entry.event_generate("<<Cut>>"))
entry_menu.add_command(label="Copy", command=lambda: entry.event_generate("<<Copy>>"))
entry_menu.add_command(label="Paste", command=lambda: entry.event_generate("<<Paste>>"))


entry.bind("<Button-3>", show_entry_menu)  # Windows/Linux
entry.bind("<Control-Button-1>", show_entry_menu)  # macOS

# ----------------- 버튼 -----------------
button_frame = tk.Frame(root)
button_frame.pack(pady=5)

folder_btn = tk.Button(button_frame, text="다운로드 폴더 선택", command=select_folder)
folder_btn.pack(side=tk.LEFT, padx=5)

submit_btn = tk.Button(button_frame, text="다운로드", command=on_submit)
submit_btn.pack(side=tk.LEFT, padx=5)

exit_btn = tk.Button(button_frame, text="종료", command=on_exit)
exit_btn.pack(side=tk.LEFT, padx=5)

# ----------------- 로그창 -----------------
log_text = ScrolledText(root, width=70, height=20, state=tk.NORMAL)
log_text.pack(padx=10, pady=10)

# downloader.py 로그창 연동
log_message.set_text_widget(log_text)

root.mainloop()