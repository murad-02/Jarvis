import requests
import json

MODEL = "phi3"

def stream_ai(prompt, callback):
    try:
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": MODEL, "prompt": prompt, "stream": True},
            stream=True,
        )

        full = ""

        for line in response.iter_lines():
            if not line:
                continue

            data = json.loads(line.decode("utf-8"))
            chunk = data.get("response", "")

            full += chunk
            callback(chunk)

        return full

    except:
        callback("Error connecting to AI.")
        return ""