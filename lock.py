# lock.py
import platform
from utils import run_cmd

def lock_screen():
    osname = platform.system()
    if osname == "Windows":
        run_cmd(["rundll32.exe", "user32.dll,LockWorkStation"])
    elif osname == "Linux":
        tried = [
            ["loginctl", "lock-session"],
            ["gnome-screensaver-command", "-l"],
            ["xdg-screensaver", "lock"],
            ["dm-tool", "lock"],
            ["qdbus", "org.freedesktop.ScreenSaver", "/ScreenSaver", "Lock"]
        ]
        for cmd in tried:
            try:
                res = run_cmd(cmd)
                if res and res.returncode == 0:
                    return
            except:
                continue
        print("[Warning] Couldn't find locker command.")
    elif osname == "Darwin":
        run_cmd(["/System/Library/CoreServices/Menu Extras/User.menu/Contents/Resources/CGSession", "-suspend"])
    else:
        print("[Error] Unsupported OS.")
