import webbrowser
import pyautogui
import time
import datetime

def handle_command(query, speak):

    query = query.lower()

    # OPEN CHROME
    if "open chrome" in query or "open google chrome" in query or "launch chrome" in query:
        speak("Opening Google Chrome")
        webbrowser.open("https://google.com")
        time.sleep(3)
        return True

    # SEARCH COMMAND
    if "search for" in query:
        search = query.split("search for", 1)[1].strip()
        if search == "":
            speak("What should I search for?")
            return True

        speak(f"Searching for {search}")
        time.sleep(1)
        pyautogui.write(search, interval=0.05)
        pyautogui.press("enter")
        return True

    # TIME
    if "time" in query:
        t = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {t}")
        return True

    return False