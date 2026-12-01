import unittest

from src.generation.citations import validate_citations


class TestCitationValidation(unittest.TestCase):

    def setUp(self):
        self.chunks = [
            {"content": "Docker port publishing maps host ports."},
            {"content": "Containers isolate applications."},
        ]

    def test_accepts_valid_citations(self):
        result = validate_citations(
            "Docker maps host ports [S1].",
            self.chunks,
        )

        self.assertTrue(result["is_valid"])
        self.assertEqual(result["valid_citations"], ["S1"])

    def test_rejects_unknown_citations(self):
        result = validate_citations(
            "Docker maps host ports [S9].",
            self.chunks,
        )

        self.assertFalse(result["is_valid"])
        self.assertEqual(result["invalid_citations"], ["S9"])

    def test_detects_missing_citations(self):
        result = validate_citations(
            "Docker maps host ports.",
            self.chunks,
        )

        self.assertFalse(result["is_valid"])
        self.assertTrue(result["missing_citations"])

    def test_accepts_multiple_valid_citations(self):
        result = validate_citations(
            "Docker maps ports [S1] and isolates applications [S2].",
            self.chunks,
        )

        self.assertTrue(result["is_valid"])
        self.assertEqual(
            result["valid_citations"],
            ["S1", "S2"],
        )

    def test_rejects_empty_answer(self):
        with self.assertRaises(ValueError):
            validate_citations("", self.chunks)


if __name__ == "__main__":
    unittest.main()