import speech_recognition as sr
import pyttsx3
import webbrowser
import requests
import musiclibrary
from client import NEWS_API_KEY, GEMINI_API_KEY

newsapi_key = NEWS_API_KEY
geminiapi_key = GEMINI_API_KEY


def speak(text):
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()


def aiprocess(command):
    r = requests.post(
        "https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent",
        headers={"x-goog-api-key": geminiapi_key, "Content-Type": "application/json"},
        json={
            "system_instruction": {"parts": [{"text": "You are Jarvis, a voice assistant. Reply in 1-2 short sentences."}]},
            "contents": [{"parts": [{"text": command}]}],
        },
    )
    if r.status_code == 200:
        return r.json()["candidates"][0]["content"]["parts"][0].get("text", "No answer.")
    print(r.text)  # debug
    return "Sorry, I couldn't reach the AI."
    if r.status_code == 200:
        return r.json()["choices"][0]["message"]["content"]
    print(r.text)  # debug
    return "Sorry, I couldn't reach the AI."


def processedcommand(command):
    command = command.lower()
    if "open youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
    elif "open google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
    elif "open github" in command:
        speak("Opening GitHub")
        webbrowser.open("https://www.github.com")
    elif "open superset" in command:
        speak("Opening Superset")
        webbrowser.open("https://joinsuperset.com/")
    elif command.startswith("play"):
        song = command.replace("play", "", 1).strip().replace(" ", "")
        if song in musiclibrary.music:
            speak(f"Playing {song}")
            webbrowser.open(musiclibrary.music[song])
        else:
            speak("Sorry, I couldn't find that song.")
    elif "news" in command:
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apiKey={newsapi_key}")
        articles = r.json().get("articles", [])[:5]
        if not articles:
            r = requests.get(f"https://newsapi.org/v2/top-headlines?language=en&apiKey={newsapi_key}")
            articles = r.json().get("articles", [])[:5]
        if articles:
            speak("Here are the top headlines")
            for a in articles:
                title = a["title"].rsplit(" - ", 1)[0]
                print(title)
                speak(title)
        else:
            speak("Sorry, I couldn't fetch the news.")
    else:
        answer = aiprocess(command)
        print(answer)
        speak(answer)


if __name__ == "__main__":
    speak("Initializing Jarvis...")

    r = sr.Recognizer()
    r.energy_threshold = 200
    r.dynamic_energy_threshold = False

    with sr.Microphone() as source:
        print("Listening...")
        try:
            audio = r.listen(source, timeout=5, phrase_time_limit=5)
            word = r.recognize_google(audio)
            print("You said: " + word)
            if word.lower() == "jarvis":
                speak("Yes, how can I help you?")
                audio = r.listen(source, timeout=5, phrase_time_limit=5)
                print("Recognizing...")
                command = r.recognize_google(audio)
                print("You said: " + command)
                processedcommand(command)
        except sr.WaitTimeoutError:
            print("No speech detected within 5 seconds.")
        except sr.UnknownValueError:
            print("Could not understand audio. Please speak clearly.")
        except sr.RequestError as e:
            print(f"Could not request results from Google; {e}")