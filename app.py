import sys
import speech_recognition as sr
from wakeword import WakeWordDetector
from stt import SpeechToText
from tts import TextToSpeech
from commands import CommandHandler

# 🧩 Fix: Ensure UTF-8 output for Windows terminals
sys.stdout.reconfigure(encoding='utf-8')


# 🎧 Universal voice listener — used for city name, folder names, etc.
def listen_user():
    recognizer = sr.Recognizer()
    microphone = sr.Microphone()
    with microphone as source:
        print("Listening for your response...")
        recognizer.adjust_for_ambient_noise(source, duration=0.3)
        audio = recognizer.listen(source, phrase_time_limit=4)
    try:
        text = recognizer.recognize_google(audio)
        print(f"You said: {text}")
        return text
    except sr.UnknownValueError:
        print("Could not understand audio.")
        return ""
    except sr.RequestError:
        print("Speech recognition service unavailable.")
        return ""


# 🧠 Main Assistant Entry Point
if __name__ == "__main__":
    # Initialize assistant modules
    wake = WakeWordDetector()
    stt = SpeechToText()
    tts = TextToSpeech()
    cmd = CommandHandler(tts)   # ✅ Pass TTS to commands

    # Immediate listening on start (no wake word for first turn)
    tts.speak("Yes, I am listening...")
    print("SYSTEM: Listening for your command...")

    recognizer = sr.Recognizer()
    microphone = sr.Microphone()

    try:
        with microphone as source:
            recognizer.adjust_for_ambient_noise(source, duration=0.3)
            print("SYSTEM: Speak your command...")
            audio = recognizer.listen(source, phrase_time_limit=4)

        try:
            command_text = recognizer.recognize_google(audio)
            print(f"You said: {command_text}")

            # 🔧 Run command and speak response
            response = cmd.run(command_text)
            if response:
                tts.speak(response)

        except sr.UnknownValueError:
            tts.speak("Sorry, I didn't catch that.")
            print("SYSTEM: Could not understand audio")

        except sr.RequestError:
            tts.speak("Speech service is unavailable right now.")
            print("SYSTEM: Speech service is unavailable right now.")
    except Exception:
        # Swallow initial listen errors to continue to wake loop
        pass

    # Wake-word loop for subsequent turns
    while True:
        if wake.listen():  # 👂 Wait until wake word detected
            tts.speak("Yes, I am listening...")
            print("SYSTEM: Listening for your command...")

            # 🎙 Capture user's next command
            with microphone as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.3)
                print("SYSTEM: Speak your command...")
                audio = recognizer.listen(source, phrase_time_limit=4)

            try:
                command_text = recognizer.recognize_google(audio)
                print(f"You said: {command_text}")

                # 🔧 Run command and speak response
                response = cmd.run(command_text)
                if response:
                    tts.speak(response)

            except sr.UnknownValueError:
                tts.speak("Sorry, I didn't catch that.")
                print("SYSTEM: Could not understand audio")

            except sr.RequestError:
                tts.speak("Speech service is unavailable right now.")
                print("SYSTEM: Speech service is unavailable right now.")
