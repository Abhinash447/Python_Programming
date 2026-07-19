
from openai import OpenAI
import os
from dotenv import load_dotenv
from speech import speak

load_dotenv()

client = OpenAI(api_key=os.getenv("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"))

def ask_jarvis_ai(user_command):
    try:
        completion = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are Jarvis, a helpful personal assistant."},
                {"role": "user", "content": user_command}
            ]
        )

        reply = completion.choices[0].message.content
        print("Jarvis AI:", reply)
        speak(reply)

    except Exception as e:
        print("AI Error:", e)
        speak("Sorry, I couldn't process that.")

