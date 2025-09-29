# sleep.py
import platform
from utils import run_cmd

def sleep_system():
    osname = platform.system()
    if osname == "Windows":
        run_cmd(["rundll32.exe", "powrprof.dll,SetSuspendState", "0", "1", "0"])
    elif osname == "Linux":
        run_cmd(["systemctl", "suspend"])
    elif osname == "Darwin":
        run_cmd(["pmset", "sleepnow"])
    else:
        print("[Error] Unsupported OS.")
