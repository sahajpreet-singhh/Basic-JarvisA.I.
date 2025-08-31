import speech_recognition as sr
import os
import webbrowser
import datetime
import pyttsx3

chatStr = ""

engine = pyttsx3.init()
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[0].id)

def say(text):
    print(f"Jarvis: {text}")
    engine.say(text)
    engine.runAndWait()

def takeCommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1  # makes recognition more natural
        audio = r.listen(source)
        try:
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-in")
            print(f"User: {query}")
            return query
        except sr.UnknownValueError:
            say("Sorry, I didn't catch that.")
            return ""
        except sr.RequestError:
            say("Speech service is unavailable right now.")
            return ""

if __name__ == '__main__':
    print("Welcome to Jarvis A.I.")
    say("Jarvis A.I. activated")

    while True:
        query = takeCommand().lower()
        if not query:
            continue

        sites = [
            ["youtube", "https://www.youtube.com"],
            ["wikipedia", "https://www.wikipedia.org"],
            ["google", "https://www.google.com"]
        ]

        for site in sites:
            if f"open {site[0]}" in query:
                say(f"Opening {site[0]}")
                webbrowser.open(site[1])
                break

        if "play music" in query or "open music" in query:
            music_path = "C:/Users/sahaj/Downloads/flute-music-363036.mp3"
            try:
                os.startfile(music_path)
            except Exception:
                say("Sorry, I couldn't play the music.")

        elif "the time" in query:
            now = datetime.datetime.now()
            say(f"Sir, the time is {now.strftime('%H:%M')}")

        elif "reset chat" in query:
            chatStr = ""
            say("Chat history reset.")

        elif "jarvis quit" in query or "exit" in query:
            say("Shutting down Jarvis. Goodbye!")
            break
