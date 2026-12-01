
import unittest
from unittest.mock import patch

from src.generation import GenerationRouter, OllamaGenerator, HostedGenerator


class MockGenerator:
    def __init__(
        self,
        answer,
        available=True,
        provider_name="mock",
    ):
        self.answer = answer
        self.available = available
        self.provider_name = provider_name

    def is_available(self):
        return self.available

    def generate(self, messages):
        return self.answer


class TestGenerationIntegration(unittest.TestCase):

    def setUp(self):
        self.config = {
            "provider": "auto",
            "fallback_to_hosted": True,
            "local": {
                "enabled": True,
                "provider": "ollama",
                "base_url": "http://localhost:11434",
                "model": "qwen2.5:3b",
                "timeout": 120,
            },
            "hosted": {
                "enabled": True,
                "provider": "openai_compatible",
                "base_url": "https://example.com/v1",
                "model": "test-model",
                "api_key_env": "RAG_HOSTED_API_KEY",
                "timeout": 60,
            },
        }

    @patch("src.generation.router.OllamaGenerator")
    @patch("src.generation.router.HostedGenerator")
    def test_router_creates_configured_providers(
        self, mock_hosted, mock_local
    ):
        GenerationRouter(self.config)

        mock_local.assert_called_once_with(
            base_url="http://localhost:11434",
            model="qwen2.5:3b",
            timeout=120,
        )

        mock_hosted.assert_called_once()

    def test_router_uses_local_adapter(self):
        local = MockGenerator(
            "Local answer",
            provider_name="ollama",
        )
        hosted = MockGenerator(
            "Hosted answer",
            provider_name="hosted",
        )

        router = GenerationRouter(
            self.config,
            local_generator=local,
            hosted_generator=hosted,
        )

        answer = router.generate([
            {"role": "user", "content": "Test"}
        ])

        self.assertEqual(answer, "Local answer")
        self.assertEqual(router.last_provider, "ollama")

    def test_router_falls_back_to_hosted_adapter(self):
        local = MockGenerator(
            "Local answer",
            available=False,
            provider_name="ollama",
        )
        hosted = MockGenerator(
            "Hosted answer",
            provider_name="hosted",
        )

        router = GenerationRouter(
            self.config,
            local_generator=local,
            hosted_generator=hosted,
        )

        answer = router.generate([
            {"role": "user", "content": "Test"}
        ])

        self.assertEqual(answer, "Hosted answer")
        self.assertEqual(router.last_provider, "hosted")


if __name__ == "__main__":
    unittest.main()
