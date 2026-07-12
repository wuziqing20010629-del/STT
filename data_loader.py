from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

from mutagen.mp3 import MP3


SUPPORTED_AUDIO_FORMATS = {".mp3", ".wav", ".flac", ".m4a"}


@dataclass
class AudioSample:
    """
    Store information about one audio file.
    """

    audio_id: str
    audio_path: Path
    language: str
    duration_seconds: float


def find_audio_files(folder_path: Path) -> list[Path]:
    """
    Find all supported audio files in a folder.
    """

    if not folder_path.exists():
        raise FileNotFoundError(
            f"Folder does not exist: {folder_path}"
        )

    audio_files = [
        file_path
        for file_path in folder_path.iterdir()
        if (
            file_path.is_file()
            and file_path.suffix.lower() in SUPPORTED_AUDIO_FORMATS
        )
    ]

    return sorted(audio_files)


def get_mp3_duration(audio_path: Path) -> float:
    """
    Read the duration of an MP3 file.
    """

    try:
        audio = MP3(audio_path)
        return float(audio.info.length)

    except Exception as error:
        raise RuntimeError(
            f"Unable to read MP3 file: {audio_path}"
        ) from error


def get_audio_duration(audio_path: Path) -> float:
    """
    Get audio duration according to its file format.
    """

    suffix = audio_path.suffix.lower()

    if suffix == ".mp3":
        return get_mp3_duration(audio_path)

    raise ValueError(
        f"Current version only supports duration reading for MP3 files: "
        f"{audio_path.name}"
    )


def load_language_data(
    data_directory: str | Path,
    folder_name: str,
    language: str,
) -> list[AudioSample]:
    """
    Load all audio files for one language.

    Example:
        data/en/
        data/zh/
    """

    data_directory = Path(data_directory)
    language_folder = data_directory / folder_name

    audio_files = find_audio_files(language_folder)

    samples: list[AudioSample] = []

    for audio_path in audio_files:
        try:
            duration_seconds = get_audio_duration(audio_path)

        except (RuntimeError, ValueError) as error:
            print(f"Warning: {error}")
            continue

        sample = AudioSample(
            audio_id=audio_path.stem,
            audio_path=audio_path,
            language=language,
            duration_seconds=duration_seconds,
        )

        samples.append(sample)

    return samples


def load_all_data(
    data_directory: str | Path = "data",
) -> list[AudioSample]:
    """
    Load both English and Chinese audio files.
    """

    dataset_settings = [
        {
            "folder_name": "en",
            "language": "english",
        },
        {
            "folder_name": "zh",
            "language": "chinese",
        },
    ]

    all_samples: list[AudioSample] = []

    for setting in dataset_settings:
        try:
            samples = load_language_data(
                data_directory=data_directory,
                folder_name=setting["folder_name"],
                language=setting["language"],
            )

            all_samples.extend(samples)

            print(
                f"Loaded {len(samples)} "
                f"{setting['language']} audio files."
            )

        except FileNotFoundError as error:
            print(f"Warning: {error}")

    return all_samples


def print_dataset_summary(
    samples: list[AudioSample],
) -> None:
    """
    Print dataset statistics.
    """

    if not samples:
        print("No audio files were loaded.")
        return

    english_samples = [
        sample
        for sample in samples
        if sample.language == "english"
    ]

    chinese_samples = [
        sample
        for sample in samples
        if sample.language == "chinese"
    ]

    total_duration = sum(
        sample.duration_seconds
        for sample in samples
    )

    english_duration = sum(
        sample.duration_seconds
        for sample in english_samples
    )

    chinese_duration = sum(
        sample.duration_seconds
        for sample in chinese_samples
    )

    print("\nDataset summary")
    print("-------------------------")
    print(f"Total files: {len(samples)}")
    print(f"English files: {len(english_samples)}")
    print(f"Chinese files: {len(chinese_samples)}")
    print(f"Total duration: {total_duration:.2f} seconds")
    print(f"Total duration: {total_duration / 60:.2f} minutes")
    print(
        f"English duration: "
        f"{english_duration:.2f} seconds"
    )
    print(
        f"Chinese duration: "
        f"{chinese_duration:.2f} seconds"
    )


if __name__ == "__main__":
    dataset = load_all_data("data")

    print_dataset_summary(dataset)

    print("\nFirst five audio files")
    print("-------------------------")

    for sample in dataset[:5]:
        print(f"Audio ID: {sample.audio_id}")
        print(f"Path: {sample.audio_path}")
        print(f"Language: {sample.language}")
        print(
            f"Duration: "
            f"{sample.duration_seconds:.2f} seconds"
        )
        print()