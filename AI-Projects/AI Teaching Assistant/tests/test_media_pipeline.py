import subprocess
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch

from video_to_mp3 import convert_videos
from mp3_to_json import transcribe_audio_files
from preprocess_json import DEFAULT_JSON_DIR, DEFAULT_OUTPUT_PATH


class MediaPipelinePathTests(unittest.TestCase):
    def test_video_conversion_uses_project_data_directories(self):
        with TemporaryDirectory() as temp:
            root = Path(temp)
            videos = root / "videos"
            audios = root / "audios"
            videos.mkdir()
            video = videos / "01 Python Tutorial ｜ Chai Aur Code #1 [video].mp4"
            video.write_bytes(b"test-video")

            with patch("video_to_mp3.subprocess.run") as run:
                outputs = convert_videos(videos, audios)

            expected = audios / "1_01 Python Tutorial.mp3"
            self.assertEqual(outputs, [expected])
            run.assert_called_once_with(
                ["ffmpeg", "-i", str(video), str(expected)],
                check=True,
            )

    def test_transcription_skips_whisper_when_no_mp3_files_exist(self):
        with TemporaryDirectory() as temp:
            audio_dir = Path(temp) / "audios"
            json_dir = Path(temp) / "jsons"
            audio_dir.mkdir()
            (audio_dir / "note.txt").write_text("no audio yet", encoding="utf-8")

            self.assertEqual(
                transcribe_audio_files(audio_dir, json_dir),
                [],
            )
            self.assertTrue(json_dir.is_dir())

    def test_default_index_paths_match_documented_project_layout(self):
        project_root = Path(__file__).resolve().parents[1]
        self.assertEqual(
            DEFAULT_JSON_DIR,
            project_root / "ML" / "Ai_Teaching_Assistant" / "jsons",
        )
        self.assertEqual(
            DEFAULT_OUTPUT_PATH,
            project_root / "embeddings.joblib",
        )


if __name__ == "__main__":
    unittest.main()
