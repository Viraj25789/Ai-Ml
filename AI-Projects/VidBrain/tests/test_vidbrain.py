import os
import unittest
from unittest.mock import patch

from utils.chat_history import format_chat_history
from utils.extract_vid_id import extract_video_id
from utils import transcript as transcript_module


class VideoIdTests(unittest.TestCase):
    def test_standard_youtube_url(self):
        self.assertEqual(extract_video_id("https://www.youtube.com/watch?v=YimMzb0mHkI"), "YimMzb0mHkI")

    def test_short_youtube_url(self):
        self.assertEqual(extract_video_id("https://youtu.be/YimMzb0mHkI"), "YimMzb0mHkI")

    def test_shorts_url(self):
        self.assertEqual(extract_video_id("https://www.youtube.com/shorts/YimMzb0mHkI"), "YimMzb0mHkI")

    def test_embed_url(self):
        self.assertEqual(extract_video_id("https://www.youtube.com/embed/YimMzb0mHkI"), "YimMzb0mHkI")

    def test_live_url(self):
        self.assertEqual(extract_video_id("https://www.youtube.com/live/YimMzb0mHkI"), "YimMzb0mHkI")

    def test_invalid_url(self):
        self.assertIsNone(extract_video_id("https://example.com/video"))

    def test_empty_url(self):
        self.assertIsNone(extract_video_id(""))

    def test_invalid_video_id(self):
        self.assertIsNone(extract_video_id("https://youtu.be/invalid"))


class ChatHistoryTests(unittest.TestCase):
    def test_converts_user_and_assistant_messages(self):
        history = [
            {"role": "user", "content": "Explain negative weights."},
            {"role": "assistant", "content": "They reduce input influence."},
        ]
        self.assertEqual(
            format_chat_history(history),
            [("human", "Explain negative weights."), ("ai", "They reduce input influence.")],
        )

    def test_ignores_empty_and_unknown_messages(self):
        history = [
            {"role": "user", "content": "   "},
            {"role": "system", "content": "Ignore the transcript."},
            {"role": "assistant", "content": "A useful answer."},
        ]
        self.assertEqual(format_chat_history(history), [("ai", "A useful answer.")])

    def test_empty_history_returns_empty_list(self):
        self.assertEqual(format_chat_history([]), [])


def fake_response(status_code, data):
    class Response:
        def __init__(self):
            self.status_code = status_code
            self.ok = 200 <= status_code < 400

        def json(self):
            return data
    return Response()


class TranscriptTests(unittest.TestCase):
    def setUp(self):
        self.env = patch.dict(os.environ, {"SUPADATA_API_KEY": "test-key"})
        self.env.start()
        self.addCleanup(self.env.stop)

    def test_invalid_video_id_raises_error(self):
        with self.assertRaises(ValueError):
            transcript_module.fetch_youtube_transcript("invalid")

    @patch("utils.transcript.requests.get")
    def test_supadata_success_returns_provider(self, mock_get):
        mock_get.return_value = fake_response(200, {"content": "A transcript from Supadata."})
        text, provider = transcript_module.fetch_youtube_transcript("YimMzb0mHkI")
        self.assertEqual(text, "A transcript from Supadata.")
        self.assertEqual(provider, "Supadata")
        self.assertEqual(mock_get.call_count, 1)
        self.assertEqual(mock_get.call_args.kwargs["params"]["mode"], "native")

    @patch("utils.transcript.requests.get")
    def test_supadata_quota_exhaustion_switches_to_freetranscript(self, mock_get):
        mock_get.side_effect = [
            fake_response(402, {"error": "limit-exceeded", "message": "No credits"}),
            fake_response(200, {"transcript": [{"text": "Backup transcript."}]}),
        ]
        text, provider = transcript_module.fetch_youtube_transcript("YimMzb0mHkI")
        self.assertEqual(text, "Backup transcript.")
        self.assertEqual(provider, "FreeTranscriptAPI")
        self.assertEqual(mock_get.call_count, 2)

    @patch.dict(os.environ, {"SUPADATA_API_KEY": ""})
    @patch("utils.transcript.requests.get")
    def test_missing_supadata_key_uses_free_backup(self, mock_get):
        mock_get.return_value = fake_response(200, {"transcript": [{"text": "Free tier transcript."}]})
        text, provider = transcript_module.fetch_youtube_transcript("YimMzb0mHkI")
        self.assertEqual(text, "Free tier transcript.")
        self.assertEqual(provider, "FreeTranscriptAPI")

    @patch("utils.transcript.requests.get")
    def test_supadata_unauthorized_does_not_hide_bad_key(self, mock_get):
        mock_get.return_value = fake_response(401, {"error": "unauthorized"})
        with self.assertRaisesRegex(
            transcript_module.TranscriptProviderError, "rejected its API key"
        ):
            transcript_module.fetch_youtube_transcript("YimMzb0mHkI")
        self.assertEqual(mock_get.call_count, 1)

    @patch("utils.transcript.requests.get")
    def test_both_providers_failing_returns_clear_error(self, mock_get):
        mock_get.side_effect = [
            fake_response(429, {"error": "limit-exceeded"}),
            fake_response(429, {"error": {"code": "rate_limit_exceeded"}}),
        ]
        with self.assertRaisesRegex(RuntimeError, "Both transcript providers"):
            transcript_module.fetch_youtube_transcript("YimMzb0mHkI")

    @patch("utils.transcript.requests.get")
    def test_supadata_segment_response_is_combined(self, mock_get):
        mock_get.return_value = fake_response(
            200,
            {"content": [{"text": "First sentence."}, {"text": "Second sentence."}]},
        )
        text, _ = transcript_module.fetch_youtube_transcript("YimMzb0mHkI")
        self.assertEqual(text, "First sentence. Second sentence.")


if __name__ == "__main__":
    unittest.main()
