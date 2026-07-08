import subprocess


def main():
    print("Model: PaddleSpeech ASR")

    command = [
        "paddlespeech",
        "asr",
        "--model", "deepspeech2offline_librispeech",
        "--lang", "en",
        "--input", "data/en/test_en_16k.wav",
        "--device", "gpu"
    ]

    result = subprocess.run(
        command,
        capture_output=True,
        text=True,
        encoding="utf-8"
    )

    print("Output:")
    print(result.stdout)

    if result.stderr:
        print("Error / Warning:")
        print(result.stderr)


if __name__ == "__main__":
    main()