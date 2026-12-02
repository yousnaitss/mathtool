
import unittest

from calc.arrays import shuffle


class TestShuffle(unittest.TestCase):

    def test_returns_none(self):
        values = [1, 2, 3, 4, 5]
        result = shuffle(values, seed=42)
        self.assertIsNone(result)

    def test_preserves_all_elements(self):
        values = [1, 2, 3, 4, 5, 6]
        original = values.copy()

        shuffle(values, seed=42)

        self.assertEqual(sorted(values), sorted(original))

    def test_reproducible_with_same_seed(self):
        first = [1, 2, 3, 4, 5, 6]
        second = first.copy()

        shuffle(first, seed=42)
        shuffle(second, seed=42)

        self.assertEqual(first, second)

    def test_empty_list(self):
        values = []
        shuffle(values, seed=42)
        self.assertEqual(values, [])

    def test_single_element(self):
        values = [10]
        shuffle(values, seed=42)
        self.assertEqual(values, [10])

    def test_all_equal(self):
        values = [7, 7, 7, 7]
        shuffle(values, seed=42)
        self.assertEqual(values, [7, 7, 7, 7])

    def test_duplicates(self):
        values = [1, 2, 2, 3, 3, 3]
        original = values.copy()

        shuffle(values, seed=10)

        self.assertEqual(sorted(values), sorted(original))


if __name__ == "__main__":
    unittest.main()
