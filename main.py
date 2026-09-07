import os
import re
import datetime
import webbrowser
import speech_recognition as sr
import pyttsx3
from pathlib import Path
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Initialize OpenAI Client
api_key = os.getenv("OPENAI_API_KEY")
client = OpenAI(api_key=api_key) if api_key else None

# Initialize Pyttsx3 TTS Engine
try:
    engine = pyttsx3.init()
    engine.setProperty('rate', 175)
    engine.setProperty('volume', 1.0)
except Exception as e:
    print(f"TTS Engine Initialization Warning: {e}")
    engine = None

chatStr = ""


def say(text):
    """Speak text using pyttsx3 text-to-speech engine."""
    print(f"Jarvis: {text}")
    if engine:
        try:
            engine.say(text)
            engine.runAndWait()
        except Exception as e:
            print(f"Speech error: {e}")


def chat(query):
    """Interact with OpenAI GPT model for continuous conversational chat."""
    global chatStr
    if not client:
        message = "OpenAI API key is missing. Please set your OPENAI_API_KEY in the .env file."
        print(message)
        say(message)
        return message

    chatStr += f"User: {query}\nJarvis: "
    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful, courteous voice assistant named Jarvis."},
                {"role": "user", "content": query}
            ]
        )
        answer = response.choices[0].message.content.strip()
        say(answer)
        chatStr += answer + "\n"
        return answer
    except Exception as e:
        print("Chat Error:", e)
        say("Sorry, I encountered an error communicating with OpenAI.")
        return "Error"


def ai(prompt):
    """Generate detailed AI text response and save it as a file inside 'Openai' folder."""
    if not client:
        say("OpenAI API key is missing. Cannot generate AI document.")
        return

    try:
        header = f"OpenAI response for Prompt: {prompt}\n" + ("*" * 40) + "\n\n"
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are an expert AI assistant."},
                {"role": "user", "content": prompt}
            ]
        )
        answer = response.choices[0].message.content.strip()
        full_text = header + answer

        output_dir = Path("Openai")
        output_dir.mkdir(exist_ok=True)

        clean_filename = re.sub(r'[^\w\s-]', '', prompt[:40]).strip().replace(' ', '_') + ".txt"
        file_path = output_dir / clean_filename
        
        with open(file_path, "w", encoding="utf-8") as f:
            f.write(full_text)

        say("Response saved to Openai directory.")
    except Exception as e:
        print("AI Error:", e)
        say("Failed to process artificial intelligence prompt.")


def takeCommand():
    """Listen to microphone input and convert speech to text using Google Speech Recognition."""
    r = sr.Recognizer()
    try:
        with sr.Microphone() as source:
            print("\nListening...")
            r.pause_threshold = 0.8
            r.adjust_for_ambient_noise(source, duration=0.5)
            audio = r.listen(source)
            print("Recognizing...")
            query = r.recognize_google(audio, language="en-in")
            print(f"User said: {query}")
            return query
    except sr.UnknownValueError:
        print("Could not understand audio.")
        return ""
    except sr.RequestError as e:
        print(f"Speech recognition service error: {e}")
        say("Speech recognition service error.")
        return ""
    except Exception as e:
        print(f"Microphone Error: {e}")
        say("Microphone hardware error or PyAudio missing.")
        return ""


if __name__ == '__main__':
    print("========================================")
    print("       Welcome to Jarvis A.I            ")
    print("========================================")
    
    if not api_key:
        print("[WARNING] OPENAI_API_KEY not detected in .env file.")
    
    say("Jarvis A.I activated")

    sites = {
        "youtube": "https://www.youtube.com",
        "wikipedia": "https://www.wikipedia.org",
        "google": "https://www.google.com",
        "github": "https://www.github.com",
        "stackoverflow": "https://www.stackoverflow.com"
    }

    while True:
        query = takeCommand().lower()
        if not query:
            continue

        opened = False
        for site, url in sites.items():
            if f"open {site}" in query:
                say(f"Opening {site}")
                webbrowser.open(url)
                opened = True
                break

        if opened:
            continue

        if "open music" in query:
            music_folder = Path(os.path.expanduser("~/Music"))
            if music_folder.exists():
                os.startfile(music_folder)
                say("Opening your Music folder.")
            else:
                say("Music directory not found.")

        elif "the time" in query:
            now = datetime.datetime.now()
            time_str = now.strftime("%I:%M %p")
            say(f"Sir, the current time is {time_str}")

        elif "open notepad" in query:
            say("Opening Notepad")
            os.system("start notepad")

        elif "open calculator" in query:
            say("Opening Calculator")
            os.system("start calc")

        elif "using artificial intelligence" in query:
            ai(prompt=query)

        elif "reset chat" in query:
            chatStr = ""
            say("Chat history has been reset.")

        elif any(exit_cmd in query for exit_cmd in ["jarvis quit", "exit", "quit", "goodbye"]):
            say("Goodbye sir, having a great day!")
            break

        else:
            print("Processing query with OpenAI...")
            chat(query)
