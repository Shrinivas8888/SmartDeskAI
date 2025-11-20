#!/usr/bin/env python3
"""
Shri ML Voice Assistant - Optimized Entry Point
This is the main entry point for the hello_shri.exe executable
"""

import os
import sys
import traceback
import speech_recognition as sr
from wakeword import WakeWordDetector
from stt import SpeechToText
from tts import TextToSpeech
from commands import CommandHandler

def main():
    """Main application entry point"""
    try:
        print("🚀 Starting Shri ML Voice Assistant...")
        print("=" * 50)
        
        # Initialize assistant modules
        print("🔧 Initializing modules...")
        wake = WakeWordDetector()
        stt = SpeechToText()
        tts = TextToSpeech()
        cmd = CommandHandler(tts)
        
        # Initialize speech recognition
        recognizer = sr.Recognizer()
        microphone = sr.Microphone()
        
        print("✅ All modules initialized successfully!")
        print("=" * 50)

        # Immediate listening on start (no wake word required for first turn)
        tts.speak("Yes, I am listening...")
        print("🤖 Shri: Yes, I am listening...")

        try:
            with microphone as source:
                recognizer.adjust_for_ambient_noise(source, duration=0.3)
                print("🎤 Speak your command...")
                audio = recognizer.listen(source, phrase_time_limit=4)

            try:
                command_text = recognizer.recognize_google(audio)
                print(f"🗣 You said: {command_text}")
                response = cmd.run(command_text)
                if response:
                    print(f"🤖 Response: {response}")
                print("-" * 30)
            except sr.UnknownValueError:
                tts.speak("Sorry, I didn't catch that.")
                print("❌ Could not understand audio")
            except sr.RequestError as e:
                tts.speak("Speech service is unavailable right now.")
                print(f"❌ Speech service error: {e}")
        except Exception as e:
            print(f"❌ Error during initial listen: {e}")

        # Main listening loop (uses wake word after the first immediate turn)
        while True:
            try:
                if wake.listen():  # Wait until wake word detected
                    print("👂 Wake word detected!")
                    tts.speak("Yes, I am listening...")
                    
                    with microphone as source:
                        recognizer.adjust_for_ambient_noise(source, duration=0.3)
                        print("🎤 Speak your command...")
                        audio = recognizer.listen(source, phrase_time_limit=4)
                    
                    try:
                        command_text = recognizer.recognize_google(audio)
                        print(f"🗣 You said: {command_text}")
                        response = cmd.run(command_text)
                        if response:
                            print(f"🤖 Response: {response}")
                        print("-" * 30)
                        
                    except sr.UnknownValueError:
                        tts.speak("Sorry, I didn't catch that.")
                        print("❌ Could not understand audio")
                    except sr.RequestError as e:
                        tts.speak("Speech service is unavailable right now.")
                        print(f"❌ Speech service error: {e}")
                        
            except KeyboardInterrupt:
                print("\n🛑 Shutting down...")
                tts.speak("Goodbye!")
                break
            except Exception as e:
                print(f"❌ Error in main loop: {e}")
                traceback.print_exc()
                tts.speak("Sorry, something went wrong. Please try again.")
                
    except Exception as e:
        print(f"❌ Failed to start Shri Assistant: {e}")
        traceback.print_exc()
        input("Press Enter to exit...")
        sys.exit(1)

if __name__ == "__main__":
    main()

