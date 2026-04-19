import whisper

model = whisper.load_model("base")

result = model.transcribe("dataset/voice_test2.mp4")

print("Transcription:")
print(result["text"])
