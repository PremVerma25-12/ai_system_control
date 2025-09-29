# logout.py
import platform
from utils import run_cmd

def logout():
    osname = platform.system()
    if osname == "Windows":
        run_cmd(["shutdown", "/l"])
    elif osname == "Linux":
        run_cmd(["gnome-session-quit", "--logout", "--no-prompt"])
    elif osname == "Darwin":
        run_cmd(["osascript", "-e", 'tell application "System Events" to log out'])
    else:
        print("[Error] Unsupported OS.")
