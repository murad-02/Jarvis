# Jarvis 🤖

Jarvis Pro is an intelligent, voice-activated desktop assistant featuring facial recognition, local LLM integration, a sleek dark-mode UI, and various automation capabilities.

## Features

- **Voice Interaction:** Listens to user queries and speaks responses using `SpeechRecognition` and `pyttsx3`.
- **Local AI Brain:** Powered by the `phi3` model via Ollama for private, fast, and conversational AI responses.
- **Facial Authentication:** Secure entry to the assistant using OpenCV face detection.
- **Local Memory:** Remembers user details (like your name) across sessions using a local JSON-based memory.
- **Desktop Automation:** Can open browsers, perform web searches, and tell the time using `pyautogui` and `webbrowser`.
- **Modern UI:** A stylish GUI built with `customtkinter`, featuring real-time chat updates and a glowing mic animation.

## Project Structure

- `main.py`: The entry point that ties together the UI, AI brain, voice interactions, and local commands.
- `ui.py`: Contains the `customtkinter` interface.
- `brain.py`: Handles streaming communication with the local Ollama LLM.
- `voice.py`: Manages Speech-to-Text (STT) and Text-to-Speech (TTS).
- `commands.py`: Executes local PC commands.
- `face.py`: OpenCV-based facial authentication.
- `memory.py`: Read/write operations for long-term memory (`memory.json`).

## Prerequisites

Before running Jarvis Pro, ensure you have the following installed:

1. **Python 3.x**
2. **Ollama:** Install [Ollama](https://ollama.com/) and download the `phi3` model:
   ```bash
   ollama run phi3
   ```

## Installation

1. Clone or download this repository.
2. (Optional but recommended) Create a virtual environment:
   ```bash
   python -m venv .venv
   .venv\Scripts\activate   # On Windows
   source .venv/bin/activate  # On macOS/Linux
   ```
3. Install the required dependencies:
   ```bash
   pip install requests pyautogui opencv-python customtkinter SpeechRecognition pyttsx3 pyaudio
   ```

   _Note: `pyaudio` may require additional binaries depending on your OS to work with `SpeechRecognition`._

## Setup & Running

1. Connect your **Webcam** for face authentication.
2. Ensure **Ollama** is running locally (`http://localhost:11434`).
3. Run the main file:
   ```bash
   python main.py
   ```

## Usage

1. **Authentication**: Wait for the webcam feed to appear. Press `Q` to authenticate and unlock Jarvis.
2. **Commands**: Once unlocked, Jarvis is active. Speak clearly into your microphone when the status shows "Listening...". You can:
   - Ask for the weather or general knowledge (routed to local AI).
   - Say "My name is [name]" to save your name in memory.
   - Say "What is my name?" to test memory.
   - Say "Open Google Chrome."
   - Say "Search for [query]" to automatically search on your PC.
   - Say "Time" to get the current time.
   - Say "Stop" or "Exit" to close Jarvis.
