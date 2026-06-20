import whisper
import sys
import os

def transcribe(audio_path: str, model_size: str = "base") -> str:
    model = whisper.load_model(model_size)
    result = model.transcribe(audio_path)
    return result["text"]

if __name__ == "__main__":
    audio_path = sys.argv[1]

    text = transcribe(audio_path)

    out_path = os.path.splitext(audio_path)[0] + "_transcript.txt"

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(text)

    print(f"Saved transcript to {out_path}")
    print(text)