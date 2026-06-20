import whisper
import time

for size in ["base", "small"]:
    print(f"\nLoading {size} model...")

    model = whisper.load_model(size)

    start = time.time()

    result = model.transcribe("sample.mp3")

    elapsed = time.time() - start

    print(f"{size}: {elapsed:.1f} seconds")
    print("Text:")
    print(result["text"])