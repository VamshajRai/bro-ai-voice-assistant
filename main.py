import speech_recognition as sr
import webbrowser
import pyttsx3
import musiclibrary
import requests
import ollama
from dotenv import load_dotenv
import os

recognizer = sr.Recognizer()
load_dotenv()  
newsapi = os.environ.get("NEWSAPI_KEY")



stop_flag = False


def push_state(state, text=""):
    try:
        requests.post("http://localhost:8000/state", json={"state": state, "text": text}, timeout=1)
    except Exception:
        pass


def speak(text):
    push_state("speaking", text)
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    push_state("idle")  


def speak_interruptible(text):
   
    push_state("speaking", text)
    engine = pyttsx3.init()
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    push_state("idle")


def aiprocess(command):
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {"role": "system", "content": "you are a virtual assistant named Bro skilled in general tasks like alexa and google cloud. Give clear, detailed, and helpful answers."},
            {"role": "user", "content": command}
        ],
        options={"num_predict": 300}
    )
    return response['message']['content']


def get_news():
    url = (
        "https://newsapi.org/v2/everything"
        f"?q=india&language=en&sortBy=publishedAt&apiKey={newsapi}"
    )
    r = requests.get(url)
    data = r.json()

    if data.get("status") == "error":
        print("NewsAPI error:", data.get("code"), data.get("message"))
    else:
        articles = data.get("articles", [])
        if articles:
            return articles

    url2 = (
        "https://newsapi.org/v2/everything"
        "?domains=timesofindia.indiatimes.com,thehindu.com,ndtv.com,hindustantimes.com"
        f"&sortBy=publishedAt&apiKey={newsapi}"
    )
    r2 = requests.get(url2)
    data2 = r2.json()

    if data2.get("status") == "error":
        print("NewsAPI error (fallback):", data2.get("code"), data2.get("message"))
        return []

    return data2.get("articles", [])


def closeWebsite():
    speak("Closing browser")
    
    os.system("taskkill /f /im chrome.exe")
    os.system("taskkill /f /im msedge.exe")
    os.system("taskkill /f /im firefox.exe")


def processCommand(c):
    c = c.lower()

    if "open google" in c:
        webbrowser.open("https://google.com")

    elif "open youtube" in c:
        webbrowser.open("https://youtube.com")

    elif "open linkedin" in c:
        webbrowser.open("https://linkedin.com")

    elif "open instagram" in c:
        webbrowser.open("https://instagram.com")
    elif "open chatgpt" in c:
        webbrowser.open("https://chatgpt.com")
    elif "open claude ai" in c:
        webbrowser.open("https://claude.ai")      
           
           


    elif "close" in c and ("google" in c or "youtube" in c or "instagram" in c
                            or "linkedin" in c or "browser" in c or "website" in c or "chatgpt" in c or "claude ai" in c):
        closeWebsite()

    elif "news" in c:
        articles = get_news()
        if not articles:
            speak("Sorry, no news articles found")
        else:
            for article in articles[:5]:
                speak_interruptible(article['title'])

    elif c.startswith("play"):
        song = c[5:].strip()
        print("Looking for song:", repr(song))
        print("Available songs:", list(musiclibrary.music.keys()))

        if song in musiclibrary.music:
            link = musiclibrary.music[song]
            webbrowser.open(link)
        else:
            match = None
            for key in musiclibrary.music:
                if song in key or key in song:
                    match = key
                    break

            if match:
                webbrowser.open(musiclibrary.music[match])
            else:
                speak(f"I don't have {song} in the music library")

    else:
        output = aiprocess(c)
        speak_interruptible(output)


if __name__ == "__main__":
    speak("Initializing....")
    push_state("idle")

    while True:
        r = sr.Recognizer()
        print("recognizing")
        push_state("idle")

        try:
            with sr.Microphone() as source:
                print("Listening")
                audio = r.listen(source, timeout=5, phrase_time_limit=5)
            word = r.recognize_google(audio)

            if word.lower() == "hello bro":
                speak("yeah")

                while True:
                    try:
                        push_state("listening")
                        with sr.Microphone() as source:
                            print("bro is activated, listening for command")
                            audio = r.listen(source, timeout=8, phrase_time_limit=8)
                        command = r.recognize_google(audio)
                        print("You said:", command)
                        push_state("listening", command)

                        if command.lower() in ["stop", "bye", "exit", "quit"]:
                            speak("Okay, bye")
                            push_state("idle")
                            break

                        processCommand(command)

                    except sr.UnknownValueError:
                        speak("Sorry, I didn't catch that. Try again")
                    except sr.WaitTimeoutError:
                        speak("I didn't hear anything, going back to sleep")
                        push_state("idle")
                        break
                    except Exception as e:
                        print("Exception type:", type(e).__name__)
                        print("Exception:", repr(e))
                        push_state("idle")
                        break

        except sr.UnknownValueError:
            print("Could not understand audio, try again")
        except sr.RequestError as e:
            print("Speech recognition service error:", e)
        except Exception as e:
            print("Exception type:", type(e).__name__)
            print("Exception:", repr(e))