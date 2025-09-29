# utils.py
import subprocess
import urllib.parse
import webbrowser

def run_cmd(cmd_list, shell=False):
    try:
        if shell:
            return subprocess.run(cmd_list, shell=True)
        else:
            return subprocess.run(cmd_list)
    except Exception as e:
        print("[Error] Running command:", e)
        return None

def open_search(query):
    if not query:
        print("[Error] No query provided.")
        return
    encoded = urllib.parse.quote_plus(query)
    url = f"https://www.google.com/search?q={encoded}"
    print(f"[Info] Searching: {query}")
    webbrowser.open(url)

def open_url(url):
    if not url:
        print("[Error] No URL provided.")
        return
    if "://" not in url:
        url = "https://" + url
    print(f"[Info] Opening URL: {url}")
    webbrowser.open(url)

def confirm(prompt="Are you sure? (yes/no): "):
    ans = input(prompt).strip().lower()
    return ans in ("y", "yes")
