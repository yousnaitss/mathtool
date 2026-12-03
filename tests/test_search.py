import unittest

from calc.arrays import binary_search


class TestBinarySearch(unittest.TestCase):

    def test_find_existing_element(self):
        values = [1, 3, 5, 7, 9]
        index = binary_search(values, 5)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 5)

    def test_find_first_element(self):
        values = [1, 3, 5, 7, 9]
        self.assertEqual(binary_search(values, 1), 0)

    def test_find_last_element(self):
        values = [1, 3, 5, 7, 9]
        index = binary_search(values, 9)
        self.assertEqual(values[index], 9)

    def test_missing_element(self):
        values = [1, 3, 5, 7, 9]
        self.assertIsNone(binary_search(values, 4))

    def test_empty_list(self):
        self.assertIsNone(binary_search([], 5))

    def test_single_element_found(self):
        self.assertEqual(binary_search([5], 5), 0)

    def test_single_element_missing(self):
        self.assertIsNone(binary_search([5], 3))

    def test_duplicates(self):
        values = [1, 2, 2, 2, 3, 4]
        index = binary_search(values, 2)
        self.assertIsNotNone(index)
        self.assertEqual(values[index], 2)

    def test_unsorted_list(self):
        with self.assertRaises(ValueError):
            binary_search([1, 5, 3, 7], 5)

    def test_value_out_of_range(self):
        with self.assertRaises(ValueError):
            binary_search([1, 2, 3], 1001)


if __name__ == "__main__":
    unittest.main()
