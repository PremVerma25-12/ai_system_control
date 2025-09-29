import speech_recognition as sr
from shutdown import shutdown_system
from restart import restart_system
from lock import lock_screen
from logout import logout
from sleep import sleep_system
from search import search_online
from open_url import open_website

def listen_once(timeout=6, phrase_time_limit=8):
    """
    Listen to microphone once and return recognized text.
    """
    r = sr.Recognizer()
    with sr.Microphone() as mic:
        print("[Voice] Listening...")
        r.adjust_for_ambient_noise(mic, duration=0.5)
        try:
            audio = r.listen(mic, timeout=timeout, phrase_time_limit=phrase_time_limit)
            text = r.recognize_google(audio)
            print(f"[Voice recognized] {text}")
            return text.lower()
        except sr.WaitTimeoutError:
            print("[Voice] Timeout. Try typing command.")
        except sr.UnknownValueError:
            print("[Voice] Couldn't understand audio. Try typing command.")
        except sr.RequestError as e:
            print("[Voice] Recognition service error:", e)
    return None

def get_command():
    """
    Ask user to choose input method: voice or text.
    Returns the command as string.
    """
    mode = input("Choose input mode: [v]oice / [t]ext: ").strip().lower()
    if mode == "v":
        cmd = listen_once()
        if cmd:
            return cmd
        else:
            return input("Type your command: ").strip().lower()
    else:
        return input("Type your command: ").strip().lower()

def execute_command(command):
    """
    Execute the command if recognized.
    """
    if not command:
        return
    if "shutdown" in command:
        shutdown_system()
    elif "restart" in command:
        restart_system()
    elif "lock" in command:
        lock_screen()
    elif "logout" in command:
        logout()
    elif "sleep" in command or "suspend" in command:
        sleep_system()
    elif "search" in command:
        query = command.replace("search", "", 1).strip()
        search_online(query)
    elif "open" in command:
        url = command.replace("open", "", 1).strip()
        open_website(url)
    elif "exit" in command or "quit" in command:
        print("[Info] Exiting program.")
        exit()
    else:
        print("[Info] Command not recognized. Try again.")

def main():
    print("AI Assistant — Voice & Text Mode. Say/type commands like 'search python', 'lock', 'shutdown'. Say 'exit' to quit.")
    
    while True:
        # Continuous listening loop
        cmd = listen_once()
        if cmd:
            execute_command(cmd)
        else:
            # Fallback to text input if voice fails
            cmd_text = input("Type your command: ").strip().lower()
            execute_command(cmd_text)

if __name__ == "__main__":
    main()
