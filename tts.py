# tts.py
import pyttsx3
import traceback

class TextToSpeech:
    def __init__(self, voice_name=None, voice_index=0, rate=170, volume=1.0):
        """
        voice_name: substring of a voice name (e.g. 'Microsoft Zira' or 'Zira')
        voice_index: fallback index if name not found
        """
        self.engine = None
        try:
            # Try explicit Windows driver first
            self.engine = pyttsx3.init('sapi5')
        except Exception:
            try:
                # Try default
                self.engine = pyttsx3.init()
            except Exception as e:
                print("Failed to initialize pyttsx3 engine:", e)
                traceback.print_exc()
                self.engine = None

        self.voice_name = voice_name
        self.voice_index = voice_index
        self.rate = rate
        self.volume = volume

        if self.engine:
            try:
                voices = self.engine.getProperty('voices')
                # choose voice by name if provided
                if voice_name:
                    matched = [v for v in voices if voice_name.lower() in (getattr(v, 'name', '') or '').lower()]
                    if matched:
                        self.engine.setProperty('voice', matched[0].id)
                    else:
                        # fallback to index if not found
                        if 0 <= voice_index < len(voices):
                            self.engine.setProperty('voice', voices[voice_index].id)
                else:
                    # set index if available
                    if voices and 0 <= voice_index < len(voices):
                        self.engine.setProperty('voice', voices[voice_index].id)

                self.engine.setProperty('rate', self.rate)
                self.engine.setProperty('volume', max(0.0, min(1.0, self.volume)))
            except Exception as e:
                print("Could not configure engine properties:", e)
                traceback.print_exc()

    def speak(self, text):
        """
        Speak text. If engine unavailable, fallback to printing.
        """
        print("ASSISTANT:", text, flush=True)
        if not self.engine:
            print("TTS engine not available — please check installation.")
            return

        try:
            self.engine.say(text)
            self.engine.runAndWait()
        except Exception as e:
            print("Error while speaking:", e)
            traceback.print_exc()
