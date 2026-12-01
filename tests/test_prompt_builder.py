
import unittest

from src.generation import build_messages


class TestPromptBuilder(unittest.TestCase):

    def test_builds_messages_with_context(self):
        chunks = [
            {
                "source": "docker_fundamentals.md",
                "chunk_index": 0,
                "content": "Docker containers isolate applications."
            }
        ]

        messages = build_messages(
            "What do Docker containers do?",
            chunks
        )

        self.assertEqual(len(messages), 2)
        self.assertEqual(messages[0]["role"], "system")
        self.assertEqual(messages[1]["role"], "user")
        self.assertIn("[S1]", messages[1]["content"])
        self.assertIn("Docker containers isolate applications.",
                      messages[1]["content"])

    def test_requires_citations(self):
        messages = build_messages(
            "What is Docker?",
            [{"source": "docker.md", "content": "Docker is a platform."}]
        )

        self.assertIn("Cite supporting sources", messages[0]["content"])

    def test_handles_missing_context(self):
        messages = build_messages("What is Docker?", [])

        self.assertIn(
            "No supporting documents were retrieved",
            messages[1]["content"]
        )

    def test_rejects_empty_question(self):
        with self.assertRaises(ValueError):
            build_messages(" ", [])


if __name__ == "__main__":
    unittest.main()
