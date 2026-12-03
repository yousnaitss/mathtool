import unittest

from calc.sorting import METHODS


class TestSorting(unittest.TestCase):

    def test_all_methods_registered(self):
        expected = {
            "bubble",
            "selection",
            "insertion",
            "counting",
            "quick",
            "merge",
            "heap"
        }
        self.assertEqual(set(METHODS.keys()), expected)

    def test_ascending(self):
        original = [5, 2, 8, 1, 2, -3, 10]

        for name, sort_function in METHODS.items():
            with self.subTest(method=name):
                values = original.copy()
                result = sort_function(values)

                self.assertEqual(values, sorted(original))
                self.assertIsNone(result)

    def test_descending(self):
        original = [5, 2, 8, 1, 2, -3, 10]

        for name, sort_function in METHODS.items():
            with self.subTest(method=name):
                values = original.copy()
                result = sort_function(values, descending=True)

                self.assertEqual(values, sorted(original, reverse=True))
                self.assertIsNone(result)

    def test_single_element(self):
        for name, sort_function in METHODS.items():
            with self.subTest(method=name):
                values = [42]
                sort_function(values)
                self.assertEqual(values, [42])

    def test_empty_list(self):
        for name, sort_function in METHODS.items():
            with self.subTest(method=name):
                values = []
                sort_function(values)
                self.assertEqual(values, [])

    def test_already_sorted(self):
        original = [1, 2, 3, 4, 5]

        for name, sort_function in METHODS.items():
            with self.subTest(method=name):
                values = original.copy()
                sort_function(values)
                self.assertEqual(values, original)

    def test_reverse_sorted(self):
        original = [5, 4, 3, 2, 1]

        for name, sort_function in METHODS.items():
            with self.subTest(method=name):
                values = original.copy()
                sort_function(values)
                self.assertEqual(values, [1, 2, 3, 4, 5])


if __name__ == "__main__":
    unittest.main()
