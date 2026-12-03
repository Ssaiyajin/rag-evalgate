
import unittest

from src.generation import BaseGenerator


class MockGenerator(BaseGenerator):

    @property
    def provider_name(self):
        return "mock"

    def generate(self, messages):
        return "Generated test answer."


class TestBaseGenerator(unittest.TestCase):

    def test_valid_provider_implementation(self):
        generator = MockGenerator()

        self.assertEqual(generator.provider_name, "mock")
        self.assertEqual(generator.generate([]), "Generated test answer.")

    def test_base_class_cannot_be_instantiated(self):
        with self.assertRaises(TypeError):
            BaseGenerator()


if __name__ == "__main__":
    unittest.main()
