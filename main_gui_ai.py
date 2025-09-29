# main_gui_ai.py
import tkinter as tk
from tkinter import simpledialog, scrolledtext
import threading
from shutdown import shutdown_system
from restart import restart_system
from lock import lock_screen
from logout import logout
from sleep import sleep_system
from search import search_online
from open_url import open_website
from tts import speak
from logger import log_command
from ai_chat import get_ai_response
import speech_recognition as sr

HOTWORD = "hey assistant"

def listen_command(timeout=5, phrase_time_limit=7):
    r = sr.Recognizer()
    with sr.Microphone() as mic:
        r.adjust_for_ambient_noise(mic, duration=0.5)
        try:
            audio = r.listen(mic, timeout=timeout, phrase_time_limit=phrase_time_limit)
            command = r.recognize_google(audio)
            return command.lower()
        except:
            return None

def execute_command(command):
    log_command(command)
    if "shutdown" in command:
        speak("Shutting down system")
        shutdown_system()
    elif "restart" in command:
        speak("Restarting system")
        restart_system()
    elif "lock" in command:
        speak("Locking system")
        lock_screen()
    elif "logout" in command:
        speak("Logging out")
        logout()
    elif "sleep" in command or "suspend" in command:
        speak("Putting system to sleep")
        sleep_system()
    elif "search" in command:
        query = command.replace("search", "", 1).strip()
        speak(f"Searching for {query}")
        search_online(query)
    elif "open" in command:
        url = command.replace("open", "", 1).strip()
        speak(f"Opening {url}")
        open_website(url)
    elif "exit" in command or "quit" in command:
        speak("Exiting assistant")
        root.destroy()
    else:
        speak("Let me find an answer for you")
        answer = get_ai_response(command)
        chat_area.config(state='normal')
        chat_area.insert(tk.END, f"\nUser: {command}\nAssistant: {answer}\n")
        chat_area.config(state='disabled')
        chat_area.yview(tk.END)
        speak(answer)

def hotword_listener():
    while True:
        command = listen_command()
        if command:
            if HOTWORD in command:
                speak("Yes, I am listening. Please say your command now.")
                command2 = listen_command()
                retries = 0
                while not command2 and retries < 2:
                    speak("I didn't hear you. Please repeat your command.")
                    command2 = listen_command()
                    retries += 1
                if command2:
                    execute_command(command2)
                else:
                    speak("Command not recognized. Try again.")
            else:
                execute_command(command)

def button_command(cmd):
    execute_command(cmd)

def text_input():
    user_input = simpledialog.askstring("Input", "Type your query or command:")
    if user_input:
        execute_command(user_input)

# GUI
root = tk.Tk()
root.title("AI Smart Assistant")
root.geometry("500x500")

tk.Label(root, text="AI Smart Assistant", font=("Arial", 18)).pack(pady=10)
chat_area = scrolledtext.ScrolledText(root, state='disabled', width=60, height=20)
chat_area.pack(pady=10)

frame = tk.Frame(root)
frame.pack()

tk.Button(frame, text="Type Command", command=text_input, width=15).grid(row=0, column=0, padx=5, pady=5)
tk.Button(frame, text="Shutdown", command=lambda: button_command("shutdown"), width=15).grid(row=0, column=1, padx=5)
tk.Button(frame, text="Restart", command=lambda: button_command("restart"), width=15).grid(row=1, column=0, padx=5, pady=5)
tk.Button(frame, text="Lock", command=lambda: button_command("lock"), width=15).grid(row=1, column=1, padx=5, pady=5)
tk.Button(frame, text="Exit", command=lambda: button_command("exit"), width=15).grid(row=2, column=0, padx=5, pady=5)

threading.Thread(target=hotword_listener, daemon=True).start()

root.mainloop()
