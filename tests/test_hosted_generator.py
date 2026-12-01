
import json
import unittest
from unittest.mock import patch

from src.generation import HostedGenerator


class MockResponse:
    def __init__(self, data):
        self.data = json.dumps(data).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def read(self):
        return self.data


class TestHostedGenerator(unittest.TestCase):

    def setUp(self):
        self.generator = HostedGenerator(
            base_url="https://example.com/v1",
            model="test-model",
        )

    def test_provider_name(self):
        self.assertEqual(self.generator.provider_name, "hosted")

    def test_rejects_empty_configuration(self):
        with self.assertRaises(ValueError):
            HostedGenerator("", "test-model")

        with self.assertRaises(ValueError):
            HostedGenerator("https://example.com/v1", "")

    def test_rejects_empty_messages(self):
        with self.assertRaises(ValueError):
            self.generator.generate([])

    @patch("src.generation.hosted.urlopen")
    def test_generates_answer(self, mock_urlopen):
        mock_urlopen.return_value = MockResponse({
            "choices": [
                {
                    "message": {
                        "content": "Docker uses containers."
                    }
                }
            ]
        })

        answer = self.generator.generate([
            {"role": "user", "content": "What is Docker?"}
        ])

        self.assertEqual(answer, "Docker uses containers.")

        request = mock_urlopen.call_args.args[0]

        self.assertEqual(
            request.full_url,
            "https://example.com/v1/chat/completions",
        )

        self.assertEqual(
            request.get_header("User-agent"),
            "rag-evalgate/1.0",
        )

    @patch("src.generation.hosted.urlopen")
    def test_rejects_unexpected_response(self, mock_urlopen):
        mock_urlopen.return_value = MockResponse({"unexpected": "data"})

        with self.assertRaises(RuntimeError):
            self.generator.generate([
                {"role": "user", "content": "Test"}
            ])


if __name__ == "__main__":
    unittest.main()
