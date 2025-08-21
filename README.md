# YouTube Downloader with Tkinter UI

이 프로젝트는 Python과 Tkinter를 이용하여 **입력창에 YouTube URL을 넣으면 동영상을 다운로드**하고, 진행 로그를 **실시간으로 텍스트창**에 보여주는 간단한 데스크톱 프로그램입니다.

---

## 기능

- 입력창에 YouTube URL 입력 → Download 버튼 클릭
- 다운로드 진행 상황을 **로그창에 실시간 표시**
- 종료 버튼으로 프로그램 종료
- 대용량 동영상도 **스트리밍 방식**으로 안전하게 다운로드
- UI와 다운로드 로직 **파일 분리 (`ui.py` / `downloader.py`)**
- Python 가상환경(venv)에서 독립적으로 실행 가능

---

## 설치 및 실행

### 1. 가상환경 생성 및 활성화

```bash
# 프로젝트 폴더 이동
cd /path/to/your/project

# 가상환경 생성 (이미 설치된 상태에선 필요없음.)
python3 -m venv uv

# 이미 설치된 상태에선
uv venv venv

# 활성화 (Mac/Linux)
source uv/bin/activate

# 필수 lib 설치
uv pip install -r requirements.txt

# Windows
uv\Scripts\activate
```

# Installer Build

```bash
#  (Mac/Linux)
pyinstaller --onefile --windowed --name "YoutubeDownloader" main.py
chmod -x dist/YoutubeDownloader
```

```bash
# Windows
pyinstaller --onefile --windowed --name "YoutubeDownloader" main.py

```
