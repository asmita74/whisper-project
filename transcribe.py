import whisper

model = whisper.load_model("base")

result = model.transcribe("sample.mp3")

print("Transcribed Text:")
print(result["text"])

print("\nDetected Language:")
print(result["language"])