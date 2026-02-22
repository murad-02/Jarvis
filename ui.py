import customtkinter as ctk
import threading
import time

class JarvisUI:
    def __init__(self):
        ctk.set_appearance_mode("dark")

        self.app = ctk.CTk()
        self.app.geometry("520x620")
        self.app.title("Jarvis Pro")

        self.title = ctk.CTkLabel(self.app, text="JARVIS", font=("Arial", 30))
        self.title.pack(pady=10)

        self.status = ctk.CTkLabel(self.app, text="Starting...", font=("Arial", 16))
        self.status.pack()

        self.mic_circle = ctk.CTkLabel(self.app, text="●", font=("Arial", 40))
        self.mic_circle.pack(pady=5)

        self.chatbox = ctk.CTkTextbox(self.app, width=480, height=420)
        self.chatbox.pack(pady=10)

        self.animate = False
        threading.Thread(target=self.glow_animation, daemon=True).start()

    def glow_animation(self):
        colors = ["#00ffff", "#00aaff", "#0077ff"]
        i = 0
        while True:
            if self.animate:
                self.mic_circle.configure(text_color=colors[i % len(colors)])
                i += 1
            time.sleep(0.3)

    def update_chat(self, text):
        self.chatbox.insert("end", text + "\n")
        self.chatbox.see("end")

    def update_status(self, text):
        self.status.configure(text=text)
        if "Listening" in text or "Thinking" in text:
            self.animate = True
        else:
            self.animate = False

    def run(self):
        self.app.mainloop()