import unittest
from calc.selection import statistic

class TestStatistic(unittest.TestCase):

    def test_first_statistic(self):
        values = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        self.assertEqual(statistic(values, 1, seed=1), 11)

    def test_middle_statistic(self):
        values = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        self.assertEqual(statistic(values, 4, seed=1), 35)

    def test_last_statistic(self):
        values = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        self.assertEqual(statistic(values, 9, seed=1), 87)

    def test_single_element(self):
        self.assertEqual(statistic([42], 1), 42)

    def test_duplicates(self):
        self.assertEqual(statistic([5, 2, 2, 9], 2, seed=1), 2)

    def test_all_equal(self):
        self.assertEqual(statistic([7, 7, 7, 7], 3, seed=1), 7)

    def test_negative_numbers(self):
        self.assertEqual(statistic([-5, -10, 0, 3], 2, seed=1), -5)

    def test_already_sorted(self):
        self.assertEqual(statistic([1, 2, 3, 4, 5], 3, seed=1), 3)

    def test_reverse_sorted(self):
        self.assertEqual(statistic([5, 4, 3, 2, 1], 3, seed=1), 3)

    def test_invalid_k_zero(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 0)

    def test_invalid_k_negative(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], -1)

    def test_invalid_k_too_large(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 4)

    def test_invalid_k_float(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 1.5)

    def test_invalid_k_bool(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], True)

    def test_empty_list(self):
        with self.assertRaises(ValueError):
            statistic([], 1)

    def test_all_ranks(self):
        original = [8, 3, 6, 1, 9, 2, 3]
        expected = sorted(original)

        for k in range(1, len(original) + 1):
            with self.subTest(k=k):
                values = original.copy()
                self.assertEqual(
                    statistic(values, k, seed=42),
                    expected[k - 1]
                )
                self.assertEqual(sorted(values), expected)


if __name__ == "__main__":
    unittest.main()
