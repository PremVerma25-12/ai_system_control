# logger.py
import datetime

def log_command(command):
    with open("command_log.txt", "a") as f:
        f.write(f"{datetime.datetime.now()}: {command}\n")
