import pvporcupine
import pyaudio
import struct

class WakeWordDetector:
    def __init__(self):
        self.porcupine = pvporcupine.create(
            access_key="OH2lrpBHpZV8Siv8ZxIZiwEeAOpBfPMgstfHmBqvXR6Zr8I0iP5Lnw==",
            keyword_paths=["assets/HELLO-SHRI_en_windows_v3_0_0.ppn"]
        )

        self.pa = pyaudio.PyAudio()
        self.stream = self.pa.open(rate=self.porcupine.sample_rate,
                                   channels=1,
                                   format=pyaudio.paInt16,
                                   input=True,
                                   frames_per_buffer=self.porcupine.frame_length)

    def listen(self):
        pcm = self.stream.read(self.porcupine.frame_length)
        pcm_unpacked = struct.unpack_from("h" * self.porcupine.frame_length, pcm)
        keyword_index = self.porcupine.process(pcm_unpacked)
        return keyword_index >= 0
