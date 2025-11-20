import whisper

model = whisper.load_model("base")
result = model.transcribe("test_audio.wav")  # put any short audio file here
print(result["text"])
