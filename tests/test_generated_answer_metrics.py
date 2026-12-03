import unittest

from src.evaluation.answer_metrics import (
    generated_answer_coverage,
)


class TestGeneratedAnswerCoverage(unittest.TestCase):

    def test_detects_fully_covered_facts(self):
        answer = (
            "A Docker image is an immutable template. "
            "A container is a runnable instance of an image."
        )

        answer_key = [
            "An image is an immutable template",
            "A container is a runnable instance of an image",
        ]

        result = generated_answer_coverage(answer, answer_key)

        self.assertEqual(result["coverage"], 1.0)
        self.assertEqual(len(result["matched_facts"]), 2)
        self.assertEqual(result["missing_facts"], [])

    def test_detects_missing_facts(self):
        answer = "A Docker image is an immutable template."

        answer_key = [
            "An image is an immutable template",
            "A container is a runnable instance of an image",
        ]

        result = generated_answer_coverage(answer, answer_key)

        self.assertEqual(result["coverage"], 0.5)
        self.assertEqual(len(result["missing_facts"]), 1)

    def test_preserves_negation(self):
        answer = "The system executes the changes."

        answer_key = [
            "The system does not execute the changes"
        ]

        result = generated_answer_coverage(answer, answer_key)

        self.assertEqual(result["coverage"], 0.0)

    def test_rejects_empty_answer_key(self):
        with self.assertRaises(ValueError):
            generated_answer_coverage("Some answer", [])

    def test_rejects_non_string_answer(self):
        with self.assertRaises(TypeError):
            generated_answer_coverage(None, ["Expected fact"])

    
    def test_handles_contractions(self):
        answer = "Terraform doesn't execute changes."

        answer_key = [
            "Terraform does not execute changes"
        ]

        result = generated_answer_coverage(answer, answer_key)

        self.assertEqual(result["coverage"], 1.0)

    def test_preserves_negation_with_opposite_meaning(self):
        answer = "Terraform executes the changes."

        answer_key = [
            "Terraform does not execute the changes"
        ]

        result = generated_answer_coverage(answer, answer_key)

        self.assertEqual(result["coverage"], 0.0)

    def test_normalizes_word_forms(self):
        answer = "The container is storing important data."

        answer_key = [
            "The container stores important data"
        ]

        result = generated_answer_coverage(answer, answer_key)

        self.assertEqual(result["coverage"], 1.0)



if __name__ == "__main__":
    unittest.main()