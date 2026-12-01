
import json
import unittest
from unittest.mock import patch

from src.generation import OllamaGenerator


class MockResponse:
    def __init__(self, data):
        self.data = json.dumps(data).encode("utf-8")

    def __enter__(self):
        return self

    def __exit__(self, *args):
        pass

    def read(self):
        return self.data


class TestOllamaGenerator(unittest.TestCase):

    def setUp(self):
        self.generator = OllamaGenerator(
            base_url="http://localhost:11434",
            model="qwen2.5:3b",
        )

    def test_provider_name(self):
        self.assertEqual(self.generator.provider_name, "ollama")

    def test_rejects_invalid_configuration(self):
        with self.assertRaises(ValueError):
            OllamaGenerator("", "qwen2.5:3b")

        with self.assertRaises(ValueError):
            OllamaGenerator("http://localhost:11434", "")

    def test_rejects_empty_messages(self):
        with self.assertRaises(ValueError):
            self.generator.generate([])

    @patch("src.generation.local.urlopen")
    def test_generates_answer(self, mock_urlopen):
        mock_urlopen.return_value = MockResponse({
            "message": {
                "content": "Docker uses containers."
            }
        })

        answer = self.generator.generate([
            {"role": "user", "content": "What is Docker?"}
        ])

        self.assertEqual(answer, "Docker uses containers.")

        request = mock_urlopen.call_args.args[0]

        self.assertEqual(
            request.full_url,
            "http://localhost:11434/api/chat",
        )

        payload = json.loads(request.data.decode("utf-8"))
        self.assertFalse(payload["stream"])

    @patch("src.generation.local.urlopen")
    def test_detects_available_model(self, mock_urlopen):
        mock_urlopen.return_value = MockResponse({
            "models": [
                {"name": "qwen2.5:3b"}
            ]
        })

        self.assertTrue(self.generator.is_available())

    @patch("src.generation.local.urlopen")
    def test_detects_missing_model(self, mock_urlopen):
        mock_urlopen.return_value = MockResponse({
            "models": [
                {"name": "llama3:8b"}
            ]
        })

        self.assertFalse(self.generator.is_available())


if __name__ == "__main__":
    unittest.main()
