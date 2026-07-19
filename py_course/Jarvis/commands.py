import webbrowser
import requests
import datetime
from speech import speak
import musicLibrary
from config import NEWS_API_KEY


def open_website(url, name):
    speak(f"Opening {name}")
    webbrowser.open(url)


def play_music(command):
    song = command.replace("play", "").strip()

    if song in musicLibrary.music:
        speak(f"Playing {song}")
        webbrowser.open(musicLibrary.music[song])
    else:
        speak("Song not found")


def get_news():
    url = f"https://newsapi.org/v2/top-headlines?country=in&apiKey={NEWS_API_KEY}"

    try:
        response = requests.get(url)
        data = response.json()

        if data["status"] == "ok":
            articles = data["articles"][:5]
            speak("Here are top headlines")

            for i, article in enumerate(articles):
                headline = article["title"]
                print(f"{i+1}. {headline}")
                speak(headline)
        else:
            speak("Unable to fetch news")

    except Exception as e:
        speak("Error fetching news")
        print(e)


def tell_time():
    time = datetime.datetime.now().strftime("%H:%M")
    speak(f"The time is {time}")


def search_google(command):
    query = command.replace("search", "").strip()
    speak(f"Searching for {query}")
    webbrowser.open(f"https://www.google.com/search?q={query}")


def process_command(command):
    if not command:
        return

    if "open google" in command:
        open_website("https://google.com", "Google")

    elif "open youtube" in command:
        open_website("https://youtube.com", "YouTube")

    elif "open facebook" in command:
        open_website("https://facebook.com", "Facebook")

    elif "open instagram" in command:
        open_website("https://instagram.com", "Instagram")

    elif command.startswith("play"):
        play_music(command)

    elif "news" in command:
        get_news()

    elif "time" in command:
        tell_time()

    elif "search" in command:
        search_google(command)

    elif "stop" in command or "exit" in command:
        speak("Shutting down")
        exit()

    else:
        speak("Sorry, I didn't understand that")