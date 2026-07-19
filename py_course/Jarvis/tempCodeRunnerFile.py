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
