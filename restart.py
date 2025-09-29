# restart.py
import platform
from utils import run_cmd, confirm

def restart_system():
    osname = platform.system()
    if not confirm("Restart now? (yes/no): "):
        print("[Cancelled] Restart aborted.")
        return
    if osname == "Windows":
        run_cmd(["shutdown", "/r", "/t", "0"])
    elif osname == "Linux":
        if run_cmd(["systemctl", "reboot"]) is None:
            run_cmd(["shutdown", "-r", "now"])
    elif osname == "Darwin":
        run_cmd(["osascript", "-e", 'tell app "System Events" to restart'])
    else:
        print("[Error] Unsupported OS.")
