"""Transcribe project MP3 files into timestamped JSON chunks with Whisper."""
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
DATA_ROOT = ROOT / "ML" / "Ai_Teaching_Assistant"
AUDIO_DIR = DATA_ROOT / "audios"
JSON_DIR = DATA_ROOT / "jsons"


def transcribe_audio_files(audio_dir=AUDIO_DIR, json_dir=JSON_DIR, model_name="large-v2"):
    """Transcribe each MP3 and save its segments as a JSON file."""
    audio_dir = Path(audio_dir)
    json_dir = Path(json_dir)
    if not audio_dir.is_dir():
        raise FileNotFoundError(f"Audio directory not found: {audio_dir}")

    json_dir.mkdir(parents=True, exist_ok=True)
    audio_files = sorted(
        path for path in audio_dir.iterdir()
        if path.is_file() and path.suffix.lower() == ".mp3"
    )
    if not audio_files:
        print("No MP3 files found. Add audio files before transcription.")
        return []

    import whisper

    model = whisper.load_model(model_name)
    outputs = []

    for audio_path in audio_files:
        parts = audio_path.stem.split("_", 1)
        if len(parts) != 2:
            print(f"Skipping MP3 with unexpected name format: {audio_path.name}")
            continue

        number, title = parts
        print(number, title)
        result = model.transcribe(
            audio=str(audio_path),
            language="hi",
            task="translate",
            word_timestamps=False,
        )

        chunks = [
            {
                "number": number,
                "title": title,
                "start": segment["start"],
                "end": segment["end"],
                "text": segment["text"],
            }
            for segment in result["segments"]
        ]
        payload = {"chunks": chunks, "text": result["text"]}
        output_path = json_dir / f"{audio_path.name}.json"
        with output_path.open("w", encoding="utf-8") as output:
            json.dump(payload, output, ensure_ascii=False, indent=2)
        outputs.append(output_path)

    return outputs


if __name__ == "__main__":
    created = transcribe_audio_files()
    print(f"Created {len(created)} transcript file(s).")
