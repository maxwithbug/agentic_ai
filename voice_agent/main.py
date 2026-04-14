from dotenv import load_dotenv

load_dotenv()
import os
import speech_recognition as sr
from groq import Groq
from gtts import gTTS
import tempfile

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def speak_afplay(text):
    tts = gTTS(text=text, lang="en")
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        tts.save(f.name)
        os.system(f"afplay {f.name}")
        os.remove(f.name)


def speak_playsound(text):
    from playsound import playsound

    tts = gTTS(text=text, lang="en")
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        tts.save(f.name)
        playsound(f.name)
        os.remove(f.name)


def speak_pygame(text):
    import pygame

    tts = gTTS(text=text, lang="en")
    with tempfile.NamedTemporaryFile(delete=False, suffix=".mp3") as f:
        tts.save(f.name)
        pygame.init()
        pygame.mixer.init()
        pygame.mixer.music.load(f.name)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy():
            pass
        pygame.mixer.quit()
        os.remove(f.name)


speak = speak_afplay
# speak = speak_playsound
# speak = speak_pygame

system_prompt = """You are a helpful and friendly personal assistant.
    Instructions:
    - Use memory if relevant to the question
    - Ignore memory if it's not relevant
    - Be natural, concise, and helpful
    """

Messages = [{"role": "system", "content": system_prompt}]


def main():
    recognizer = sr.Recognizer()

    while True:  # ← loop so messages keep appending
        with sr.Microphone() as source:
            recognizer.adjust_for_ambient_noise(source)
            print("Listening...")
            recognizer.pause_threshold = 2
            audio = recognizer.listen(source)
            print("Processing...")
            stt = recognizer.recognize_google(audio, language="en-US")
            print(f"You said: {stt}")

        if stt.lower() in ["exit", "quit", "stop"]:
            print("👋 Goodbye!")
            break

        try:
            Messages.append({"role": "user", "content": stt})  # ← appends each turn
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=Messages,
            )
            answer = response.choices[0].message.content
            Messages.append({"role": "assistant", "content": answer})  # ← saves reply
            print(f"AI🤖: {answer}")
            print(f"📝 History: {len(Messages)} messages")  # ← confirm appending
            speak(answer)
        except Exception as e:
            print(f"Error querying Groq: {e}")


main()
