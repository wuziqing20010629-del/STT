import torch
import whisper


def main():
    device = "cuda" if torch.cuda.is_available() else "cpu"

    print("Model: OpenAI Whisper")
    print("CUDA available:", torch.cuda.is_available())
    print("Using device:", device)

    model = whisper.load_model("base", device=device)

    result = model.transcribe(
        "data/en/test.wav",
        language="en",
        task="transcribe",
        fp16=(device == "cuda")
    )

    print("Transcription:")
    print(result["text"])


if __name__ == "__main__":
    main()