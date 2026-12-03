
import unittest

from src.evaluation.answer_metrics import answer_coverage


class TestAnswerCoverage(unittest.TestCase):

    def test_exact_fact_is_matched(self):
        chunks = [
            {"content": "Docker port publishing maps host ports to container ports."}
        ]
        result = answer_coverage(
            chunks,
            ["Docker port publishing maps host ports to container ports"]
        )
        self.assertEqual(result["coverage"], 1.0)

    def test_word_form_variation_is_matched(self):
        chunks = [
            {"content": "The container stores data in a writable layer."}
        ]
        result = answer_coverage(
            chunks,
            ["The container stores data in a writable layer"]
        )
        self.assertEqual(result["coverage"], 1.0)

    def test_negation_is_not_ignored(self):
        chunks = [
            {"content": "Terraform plans the changes but does execute them."}
        ]
        result = answer_coverage(
            chunks,
            ["Terraform does not execute the changes"]
        )
        self.assertEqual(result["coverage"], 0.0)

    def test_empty_answer_key_raises_error(self):
        with self.assertRaises(ValueError):
            answer_coverage([], [])


if __name__ == "__main__":
    unittest.main()
