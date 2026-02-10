import queue
import sounddevice as sd
import json
from vosk import Model, KaldiRecognizer
import pyttsx3
from datetime import datetime
import webbrowser

# ---------------- VOICE ENGINE ----------------
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


# ---------------- LOAD MODEL ----------------
model = Model("vosk-model-small-en-us-0.15")
recognizer = KaldiRecognizer(model, 16000)

audio_queue = queue.Queue()

def callback(indata, frames, time, status):
    audio_queue.put(bytes(indata))


# ---------------- COMMAND HANDLER ----------------
def handle_command(text):
    text = text.lower()
    print("You said:", text)

    if any(word in text for word in ["hello", "hi", "hey"]):
        speak("Hello, how can I help you")

    elif "time" in text:
        now = datetime.now().strftime("%H:%M")
        speak(f"Current time is {now}")

    elif "date" in text or "day" in text:
        today = datetime.now().strftime("%d %B %Y")
        speak(f"Today's date is {today}")

    elif "search" in text or "google" in text:
        speak("Type what should I search")
        query = input("Search query: ")
        webbrowser.open(f"https://www.google.com/search?q={query}")
        speak("Opening search results")

    elif "your name" in text:
        speak("I am your Python voice assistant")

    elif "stop" in text or "exit" in text or "bye" in text:
        speak("Goodbye")
        exit()

    else:
        speak("Please repeat command")


# ---------------- MAIN LOOP ----------------
speak("Voice assistant started")

with sd.RawInputStream(
        device=1,              # your mic device number
        samplerate=16000,
        blocksize=8000,
        dtype='int16',
        channels=1,
        callback=callback):

    while True:
        data = audio_queue.get()
        if recognizer.AcceptWaveform(data):
            result = json.loads(recognizer.Result())
            command = result.get("text", "")
            if command:
                handle_command(command)
