# test_tts.py
import pyttsx3, traceback

def test_tts():
    try:
        engine = pyttsx3.init('sapi5')   # force Windows SAPI5
    except Exception as e:
        print("Engine init failed:", e)
        return

    try:
        voices = engine.getProperty('voices')
        print("Number of voices:", len(voices))
        for i, v in enumerate(voices):
            # voice.id may be long; show name if available
            print(i, getattr(v, 'id', ''), getattr(v, 'name', ''))
    except Exception as e:
        print("Getting voices failed:", e)

    try:
        engine.say("Testing text to speech. The time is now.")
        engine.runAndWait()
        print("Speak succeeded.")
    except Exception as e:
        print("Speak failed:", e)
        traceback.print_exc()

if __name__ == "__main__":
    test_tts()
