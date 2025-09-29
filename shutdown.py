# shutdown.py
import platform
from utils import run_cmd, confirm

def shutdown_system():
    osname = platform.system()
    if not confirm("Shutdown now? (yes/no): "):
        print("[Cancelled] Shutdown aborted.")
        return
    if osname == "Windows":
        run_cmd(["shutdown", "/s", "/t", "0"])
    elif osname == "Linux":
        if run_cmd(["systemctl", "poweroff"]) is None:
            run_cmd(["shutdown", "-h", "now"])
    elif osname == "Darwin":
        run_cmd(["osascript", "-e", 'tell app "System Events" to shut down'])
    else:
        print("[Error] Unsupported OS.")
