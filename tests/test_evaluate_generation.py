import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from src.evaluation import evaluate_generation


class TestGenerationEvaluation(unittest.TestCase):

    def test_saves_retrieved_chunk_content(self):
        fake_result = {
            "question": "What is Docker?",
            "answer": "Docker runs containers [S1].",
            "provider": "hosted",
            "retrieved_chunks": [
                {
                    "source": "docker_fundamentals.md",
                    "chunk_index": 0,
                    "score": 0.95,
                    "content": "Docker is a container platform.",
                }
            ],
            "citation_validation": {
                "is_valid": True,
                "valid_citations": ["S1"],
                "invalid_citations": [],
                "missing_citations": False,
            },
        }

        class FakePipeline:
            def answer(self, question):
                return fake_result

        with tempfile.TemporaryDirectory() as temp_dir:
            questions_file = Path(temp_dir) / "questions.json"
            results_file = Path(temp_dir) / "results.json"

            questions_file.write_text(
                json.dumps({
                    "questions": [{
                        "id": "TEST-001",
                        "question": "What is Docker?",
                        "answer_key": ["Docker"],
                    }]
                }),
                encoding="utf-8",
            )

            with (
                patch.object(
                    evaluate_generation,
                    "QUESTIONS_FILE",
                    questions_file,
                ),
                patch.object(
                    evaluate_generation,
                    "RESULTS_FILE",
                    results_file,
                ),
                patch.object(
                    evaluate_generation,
                    "RAGGenerationPipeline",
                    return_value=FakePipeline(),
                ),
            ):
                evaluate_generation.evaluate_generation()

            saved_results = json.loads(
                results_file.read_text(encoding="utf-8")
            )

            chunk = saved_results["results"][0]["retrieved_chunks"][0]

            self.assertEqual(
                chunk["source"],
                "docker_fundamentals.md",
            )
            self.assertEqual(chunk["chunk_index"], 0)
            self.assertEqual(chunk["score"], 0.95)
            self.assertEqual(
                chunk["content"],
                "Docker is a container platform.",
            )


if __name__ == "__main__":
    unittest.main()
