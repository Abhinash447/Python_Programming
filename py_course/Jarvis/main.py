from speech import speak, listen
from commands import process_command
from config import WAKE_WORD

def main():
    speak("Jarvis is active")

    while True:
        print("🎤 Waiting for wake word...")

        word = listen(timeout=3, phrase_time_limit=2)

        if word and WAKE_WORD in word:
            speak("Listening")

            print("🎧 Say command...")
            command = listen()

            if command:
                print("Command:", command)
                process_command(command)
            else:
                speak("I didn't catch that")


if __name__ == "__main__":
    main()

    

# =====================================================

# import speech_recognition as sr
# import webbrowser
# import pyttsx3
# import musicLibrary
# import requests
# from dotenv import load_dotenv
# import os
# from openai import OpenAI

# recognizer = sr.Recognizer()
# engine = pyttsx3.init()
# newsapi = "f92fa95d68b349d58f44982b3249df4e"

# def speak(text):
#     print("Jarvis:", text)
#     engine.say(text)
#     engine.runAndWait()

# def aiProcess(command):
#     client = OpenAI(api_key=os.getenv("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"))

# def processCommand(command):
#     command = command.lower()

#     if "open google" in command:
#         webbrowser.open("https://google.com")
#     elif "open youtube" in command:
#         webbrowser.open("https://youtube.com")
#     elif "open facebook" in command:
#         webbrowser.open("https://facebook.com")
#     elif "open instagram" in command:
#         webbrowser.open("https://instagram.com")
#     elif command.startswith("play"):
#         song = command.replace("play", "").strip()

#         if song in musicLibrary.music:
#             link = musicLibrary.music[song]
#             speak(f"Playing {song}")
#             webbrowser.open(link)
#         else:
#             speak("Song not found")
#     elif "news" in command:
#         url = f"https://newsapi.org/v2/top-headlines?country=us&apiKey={newsapi}"
        
#         try:
#             r = requests.get(url)
#             data = r.json()

#             if data["status"] == "ok":
#                 articles = data["articles"]
                
#                 speak("Here are the top headlines")
                
#                 for i, article in enumerate(articles[:5]):  # top 5 headlines
#                     headline = article["title"]
#                     print(f"{i+1}. {headline}")
#                     speak(headline)
#             else:
#                 speak("Sorry, I couldn't fetch the news.")
        
#         except Exception as e:
#             speak("There was an error fetching the news.")
#             print(e)

#     else:
#         pass

# if __name__ == "__main__":
#     speak("Jarvis is active")

#     with sr.Microphone() as source:
#         recognizer.adjust_for_ambient_noise(source)

#         while True:
#             try:
#                 print("🎤 Waiting for wake word: jarvis")

#                 audio = recognizer.listen(source, timeout=3, phrase_time_limit=2)
#                 word = recognizer.recognize_google(audio).lower()

#                 if "jarvis" in word:
#                     speak("Listening")

#                     print("🎧 Say command...")
#                     audio = recognizer.listen(source, timeout=5)
#                     command = recognizer.recognize_google(audio)

#                     print("Command:", command)
#                     processCommand(command)

#             except sr.WaitTimeoutError:
#                 print("⏳ No speech detected")
#             except sr.UnknownValueError:
#                 print("❌ Could not understand")
#             except Exception as e:
#                 print("Error:", e)























