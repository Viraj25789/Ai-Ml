"""Convert course videos to MP3 files in the project's data directory."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parent
DATA_ROOT = ROOT / "ML" / "Ai_Teaching_Assistant"
VIDEO_DIR = DATA_ROOT / "videos"
AUDIO_DIR = DATA_ROOT / "audios"


def convert_videos(video_dir=VIDEO_DIR, audio_dir=AUDIO_DIR):
    """Convert each named course video to an MP3 file."""
    video_dir = Path(video_dir)
    audio_dir = Path(audio_dir)
    if not video_dir.is_dir():
        raise FileNotFoundError(f"Video directory not found: {video_dir}")

    audio_dir.mkdir(parents=True, exist_ok=True)
    converted = []

    for video_path in sorted(video_dir.iterdir()):
        if not video_path.is_file() or video_path.name == "note.txt":
            continue

        name_without_id = video_path.name.split(" [")[0]
        name_parts = name_without_id.split(" #", 1)
        if len(name_parts) != 2:
            print(f"Skipping file with unexpected name format: {video_path.name}")
            continue

        tutorial_number = name_parts[1]
        file_name = video_path.name.split(" ｜ ")[0]
        output_path = audio_dir / f"{tutorial_number}_{file_name}.mp3"

        subprocess.run(
            ["ffmpeg", "-i", str(video_path), str(output_path)],
            check=True,
        )
        converted.append(output_path)

    return converted


if __name__ == "__main__":
    outputs = convert_videos()
    print(f"Converted {len(outputs)} video(s).")
