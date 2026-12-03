
import unittest
from types import SimpleNamespace
from unittest.mock import Mock

from src.generation.pipeline import RAGGenerationPipeline


class TestRAGGenerationPipeline(unittest.TestCase):

    def setUp(self):
        self.config = {
            "provider": "hosted",
            "generation": {
                "temperature": 0.1,
                "max_tokens": 512,
                "top_k": 5,
                "require_citations": True,
                "abstain_without_evidence": True,
            },
        }

        self.chunks = [
            {
                "source": "docker_fundamentals.md",
                "chunk_index": 0,
                "content": "Docker port publishing maps host ports.",
                "score": 0.9,
            }
        ]

        self.retriever = Mock()
        self.retriever.search.return_value = self.chunks

        self.router = Mock()
        self.router.hosted_generator = SimpleNamespace(
            provider_name="hosted"
        )
        self.router.last_provider = "hosted"
        self.router.generate.return_value = (
            "Docker maps host ports to container ports [S1]."
        )

        self.pipeline = RAGGenerationPipeline(
            config=self.config,
            retriever=self.retriever,
            router=self.router,
        )

    def test_runs_complete_pipeline(self):
        result = self.pipeline.answer(
            "What does Docker port publishing do?"
        )

        self.assertEqual(result["provider"], "hosted")
        self.assertIn("[S1]", result["answer"])
        self.assertTrue(
            result["citation_validation"]["is_valid"]
        )
        self.assertEqual(len(result["retrieved_chunks"]), 1)

    def test_uses_configured_top_k(self):
        self.pipeline.answer("What does Docker do?")

        self.retriever.search.assert_called_once_with(
            "What does Docker do?",
            top_k=5,
        )

    def test_rejects_empty_question(self):
        with self.assertRaises(ValueError):
            self.pipeline.answer("")

        self.retriever.search.assert_not_called()

    def test_reports_invalid_citations(self):
        self.router.generate.return_value = (
            "Docker maps host ports [S9]."
        )

        result = self.pipeline.answer(
            "What does Docker port publishing do?"
        )

        self.assertFalse(
            result["citation_validation"]["is_valid"]
        )
        self.assertEqual(
            result["citation_validation"]["invalid_citations"],
            ["S9"],
        )


if __name__ == "__main__":
    unittest.main()
