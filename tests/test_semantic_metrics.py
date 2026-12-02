
import unittest
from unittest.mock import MagicMock, patch

import numpy as np

from src.evaluation.semantic_metrics import SemanticEvaluator


class TestSemanticEvaluator(unittest.TestCase):

    @patch("src.evaluation.semantic_metrics.SentenceTransformer")
    def setUp(self, mock_transformer):
        self.mock_model = MagicMock()
        mock_transformer.return_value = self.mock_model

        self.evaluator = SemanticEvaluator()

    def test_returns_cosine_similarity(self):
        self.mock_model.encode.return_value = np.array([
            [1.0, 0.0],
            [0.8, 0.6],
        ])

        score = self.evaluator.similarity(
            "Docker manages containers.",
            "Docker manages containers."
        )

        self.assertAlmostEqual(score, 0.8)

    def test_rejects_non_string_answer(self):
        with self.assertRaises(TypeError):
            self.evaluator.similarity(
                123,
                "Expected fact"
            )

    def test_rejects_empty_text(self):
        with self.assertRaises(ValueError):
            self.evaluator.similarity(
                "",
                "Expected fact"
            )

    
    def test_evaluates_multiple_expected_facts(self):
        self.mock_model.encode.side_effect = [
            np.array([
                [1.0, 0.0],
                [0.9, 0.1],
            ]),
            np.array([
                [1.0, 0.0],
                [0.7, 0.3],
            ]),
        ]

        result = self.evaluator.evaluate(
            "Docker manages containers.",
            [
                "Docker manages containers.",
                "Docker uses images."
            ]
        )

        self.assertEqual(len(result["fact_scores"]), 2)
        self.assertAlmostEqual(
            result["average_similarity"],
            0.8
        )


    def test_rejects_empty_answer_key(self):
        with self.assertRaises(ValueError):
            self.evaluator.evaluate(
                "Some answer",
                []
            )


    def test_detects_negation(self):
        from src.evaluation.semantic_metrics import has_negation

        self.assertTrue(has_negation("Terraform does not execute changes."))

    def test_detects_contractions(self):
        from src.evaluation.semantic_metrics import has_negation

        self.assertTrue(has_negation("Terraform doesn't execute changes."))

    def test_accepts_positive_statement(self):
        from src.evaluation.semantic_metrics import has_negation

        self.assertFalse(has_negation("Terraform executes changes."))

    def test_rejects_opposite_negation(self):
        score = self.evaluator.similarity(
            "Terraform executes changes.",
            "Terraform does not execute changes."
        )

        self.assertEqual(score, 0.0)
        self.mock_model.encode.assert_not_called()

if __name__ == "__main__":
    unittest.main()
