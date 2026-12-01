
import unittest

from src.generation import BaseGenerator, GenerationRouter


class MockGenerator(BaseGenerator):
    def __init__(self, name, answer="test answer", available=True, fail=False):
        self.name = name
        self.answer = answer
        self.available = available
        self.fail = fail

    @property
    def provider_name(self):
        return self.name

    def is_available(self):
        return self.available

    def generate(self, messages):
        if self.fail:
            raise RuntimeError("Mock generation failure")
        return self.answer


class TestGenerationRouter(unittest.TestCase):
    def setUp(self):
        self.hosted = MockGenerator("hosted", "Hosted answer")
        self.local = MockGenerator("local", "Local answer")

        self.config = {
            "provider": "auto",
            "fallback_to_hosted": True,
            "local": {"enabled": False},
            "hosted": {"enabled": True},
        }

        self.messages = [{"role": "user", "content": "Test"}]

    def test_auto_uses_hosted_when_local_disabled(self):
        router = GenerationRouter(self.config, self.local, self.hosted)
        self.assertEqual(router.generate(self.messages), "Hosted answer")

    def test_auto_uses_local_when_available(self):
        self.config["local"]["enabled"] = True
        router = GenerationRouter(self.config, self.local, self.hosted)
        self.assertEqual(router.generate(self.messages), "Local answer")

    def test_auto_falls_back_when_local_unavailable(self):
        self.config["local"]["enabled"] = True
        self.local.available = False
        router = GenerationRouter(self.config, self.local, self.hosted)
        self.assertEqual(router.generate(self.messages), "Hosted answer")

    def test_auto_falls_back_when_local_generation_fails(self):
        self.config["local"]["enabled"] = True
        self.local.fail = True
        router = GenerationRouter(self.config, self.local, self.hosted)
        self.assertEqual(router.generate(self.messages), "Hosted answer")

    def test_disabled_fallback_raises_error(self):
        self.config["local"]["enabled"] = True
        self.config["fallback_to_hosted"] = False
        self.local.available = False

        router = GenerationRouter(self.config, self.local, self.hosted)

        with self.assertRaises(RuntimeError):
            router.generate(self.messages)

    def test_rejects_empty_messages(self):
        router = GenerationRouter(self.config, self.local, self.hosted)

        with self.assertRaises(ValueError):
            router.generate([])


if __name__ == "__main__":
    unittest.main()
