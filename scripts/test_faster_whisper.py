from faster_whisper import WhisperModel


def main():
    print("Model: faster-whisper")

    model = WhisperModel(
        "base",
        device="cuda",
        compute_type="float16"
    )

    segments, info = model.transcribe(
        "data/en/test.wav",
        language="en",
        beam_size=1
    )

    print("Detected language:", info.language)
    print("Transcription:")

    for segment in segments:
        print(segment.text)


if __name__ == "__main__":
    main()