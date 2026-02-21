import time
import pyautogui

files = [
    "index.html",
    "agents.html",
    "contacts.html",
    "technology.html",
    "script.js",
    "styles.css",
]

time.sleep(5)  # VS Code 클릭할 시간

for filename in files:
    # 새 파일 생성 (Ctrl+N)
    pyautogui.hotkey("ctrl", "n")
    time.sleep(1)

    # 기존 파일 내용 읽기
    with open(filename, "r", encoding="utf-8") as f:
        content = f.read()

    # 클립보드에 복사 후 붙여넣기 (유니코드/특수문자 안전)
    pyautogui.write(content, interval=0.01)

    # 저장 (Ctrl+S)
    pyautogui.hotkey("ctrl", "s")
    time.sleep(1)

    # 파일 이름 입력
    pyautogui.write("demo_" + filename)
    pyautogui.press("enter")

    time.sleep(2)