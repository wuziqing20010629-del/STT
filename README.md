# STT Sustainability Experiment

This project compares three speech-to-text deployment approaches:

1. OpenAI Whisper
2. faster-whisper
3. PaddleSpeech ASR

The project focuses on transcription performance, runtime, real-time factor, hardware usage, and sustainability-related metrics.

## Project Structure

```text
STT_Experiment/
├── scripts/
│   ├── test_openai_whisper.py
│   ├── test_faster_whisper.py
│   └── test_paddlespeech.py
├── data/
│   ├── en/
│   └── zh/
├── outputs/
├── README.md
├── requirements.txt
└── .gitignore