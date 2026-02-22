import speech_recognition as sr
import pyttsx3

engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text, ui_callback=None):
    if ui_callback:
        ui_callback(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

def listen(ui_callback=None):
    r = sr.Recognizer()

    with sr.Microphone() as source:
        print("Listening...")
        r.energy_threshold = 250
        r.pause_threshold = 1.0
        r.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = r.listen(source, timeout=6, phrase_time_limit=6)
        except:
            return ""

    try:
        text = r.recognize_google(audio, language="en-US")
        if ui_callback:
            ui_callback(f"You: {text}")
        return text.lower()
    except:
        return ""