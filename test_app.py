import unittest
from logic import AUTHOR, arithmetic_progression_sum


class TestArithmeticProgression(unittest.TestCase):
    def test_author_present(self):
        self.assertEqual(AUTHOR, "Чернега Катерина Володимирівна")

    def test_standard_values(self):
        self.assertEqual(arithmetic_progression_sum(1), 2)
        self.assertEqual(arithmetic_progression_sum(3), 12)
        self.assertEqual(arithmetic_progression_sum(5), 30)

    def test_zero_elements(self):
        self.assertEqual(arithmetic_progression_sum(0), 0)

    def test_negative_raises_value_error(self):
        with self.assertRaises(ValueError):
            arithmetic_progression_sum(-3)


if __name__ == "__main__":
    unittest.main()