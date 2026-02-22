import threading
from brain import stream_ai
from voice import speak, listen
from commands import handle_command
from memory import remember, recall
from ui import JarvisUI
from face import authenticate

conversation_memory = []
ui = JarvisUI()

def jarvis_loop():
    speak("Jarvis activated.", ui.update_chat)

    while True:
        ui.update_status("Listening...")
        query = listen(ui.update_chat)

        if query == "":
            continue

        query = query.lower()

        # ---------------- STOP ----------------
        if "exit" in query or "stop" in query:
            speak("Shutting down.", ui.update_chat)
            break

        # ---------------- NAME MEMORY ----------------
        if "my name is" in query:
            name = query.replace("my name is", "").strip()
            remember("user_name", name)
            speak(f"I will remember that, {name}.", ui.update_chat)
            continue

        if "what is my name" in query:
            name = recall("user_name")
            if name:
                speak(f"Your name is {name}.", ui.update_chat)
            else:
                speak("I don't know your name yet.", ui.update_chat)
            continue

        # ---------------- LOCAL COMMANDS FIRST ----------------
        handled = handle_command(query, lambda t: speak(t, ui.update_chat))
        if handled:
            continue

        # ---------------- AI CHAT ----------------
        ui.update_status("Thinking...")

        full_text = ""

        def stream_callback(chunk):
            nonlocal full_text
            full_text += chunk
            ui.update_chat(chunk)

        prompt = (
            "You are Jarvis, a helpful assistant. "
            "Answer clearly in English.\n"
            + "\n".join(conversation_memory[-4:])
            + "\nUser: "
            + query
        )

        reply = stream_ai(prompt, stream_callback)

        conversation_memory.append("User: " + query)
        conversation_memory.append("Jarvis: " + reply)

        speak(reply, ui.update_chat)
        ui.update_status("Idle")


def start_system():
    allowed = authenticate()
    if allowed:
        threading.Thread(target=jarvis_loop, daemon=True).start()

threading.Thread(target=start_system, daemon=True).start()
ui.run()