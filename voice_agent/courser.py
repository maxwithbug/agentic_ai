from dotenv import load_dotenv

load_dotenv()
import os
import json
import requests
import speech_recognition as sr
from groq import Groq  # ← removed BaseModel from here
from pydantic import BaseModel, Field  # ← BaseModel from pydantic not groq
from typing import Optional  # ← Optional from typing not pymongo
from gtts import gTTS
import tempfile

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

# ---------------- TTS ---------------- #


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

# ---------------- TOOLS ---------------- #


def get_weather(city: str):
    url = f"https://wttr.in/{city.lower()}?format=%C+%t"
    try:
        response = requests.get(url, timeout=5)
        if response.status_code == 200:
            return f"The weather in {city} is {response.text}"
        return "Weather service currently unavailable."
    except Exception:
        return "Could not connect to weather service."


def run_command(cmd: str):
    result = os.popen(cmd).read()
    return result if result else "Command executed with no output."


available_tool = {
    "get_weather": get_weather,
    "run_command": run_command,
}

# ---------------- SYSTEM PROMPT ---------------- #

SYSTEM_PROMPT = """
    You are a highly analytical and helpful AI assistant.

    ### CRITICAL RULES:
    1. You MUST respond ONLY with a single valid JSON object — no plain text ever.
    2. For weather queries you MUST call the get_weather tool — NEVER say you don't have real-time access.
    3. Follow sequence: analyse -> TOOL (if needed) -> result.

    ### SCHEMA:
    {
      "step": "analyse" | "think" | "validate" | "TOOL" | "result",
      "content": "reasoning or final answer",
      "tool": "tool name if applicable",
      "input": "tool input if applicable"
    }

    ### AVAILABLE TOOLS:
    - get_weather(city): ALWAYS use for ANY weather question. Never skip it.
    - run_command(cmd): executes shell commands on user's system.

    ### EXAMPLE:
    User: What is the weather of Kolkata?
    Output: { "step": "analyse", "content": "User wants weather for Kolkata. I must call get_weather." }
    Output: { "step": "TOOL", "tool": "get_weather", "input": "kolkata" }
    [Observation: The weather in kolkata is Sunny +28C]
    Output: { "step": "result", "content": "The weather in Kolkata is sunny with 28C." }
"""

# ---------------- STT ---------------- #


def listen():
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        recognizer.adjust_for_ambient_noise(source)
        print("🎙️  Listening...")
        recognizer.pause_threshold = 2
        audio = recognizer.listen(source)
        print("Processing...")
        stt = recognizer.recognize_google(audio, language="en-US")
        print(f"You said: {stt}")
        return stt


# ---------------- MAIN LOOP ---------------- #

messages_history = [{"role": "system", "content": SYSTEM_PROMPT}]

print("\n🤖 Voice Agent Ready! Say 'exit' or 'quit' to stop.\n")

while True:
    query = listen()

    if query.lower() in ["exit", "quit", "stop"]:
        speak("Goodbye!")
        break

    messages_history.append({"role": "user", "content": query})

    while True:
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            response_format={"type": "json_object"},  # ← not MyOutputFormat
            messages=messages_history,
        )

        content = response.choices[0].message.content

        try:
            parsed_response = json.loads(content)
        except json.JSONDecodeError:
            print("❌ Invalid JSON")
            break

        messages_history.append({"role": "assistant", "content": content})

        step = parsed_response.get("step")
        text = parsed_response.get("content")

        if step == "TOOL":
            tool_name = parsed_response.get("tool")
            tool_input = parsed_response.get("input")
            print(f"🛠 Calling {tool_name}({tool_input})")
            if tool_name in available_tool:
                result = available_tool[tool_name](tool_input)
                print(f"🛠 Result: {result}")
                messages_history.append(
                    {
                        "role": "user",
                        "content": json.dumps({"step": "observe", "output": result}),
                    }
                )
                continue
            else:
                print("❌ Tool not found")
                break

        elif step in ["analyse", "analyze", "think", "validate"]:
            print(f"🧠 {step.upper()}: {text}")
            continue

        elif step == "result":
            print(f"\n🤖 {text}\n")
            speak(text)
            break

        else:
            print(f"⚠ Unknown step: {step}")
            break
