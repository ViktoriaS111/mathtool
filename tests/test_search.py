import unittest
from calc.arrays import binary_search

class BinarySearchTests(unittest.TestCase):
    def test_found_values_including_zero_index(self):
        values = [-10, -3, 0, 4, 9, 15, 27]
        for target in values:
            with self.subTest(target=target):
                index = binary_search(values, target)
                self.assertIsNotNone(index)
                self.assertEqual(values[index], target)
        first_index = binary_search(values, -10)
        self.assertEqual(first_index, 0)
        self.assertEqual(values[first_index], -10)

    def test_duplicates(self):
        values = [1, 2, 2, 2, 5, 8, 8, 12]
        for target in (2, 8):
            with self.subTest(target=target):
                index = binary_search(values, target)
                self.assertIsNotNone(index)
                self.assertEqual(values[index], target)

    def test_not_found_returns_none(self):
        cases = [
            ([], 5),
            ([10], 5),
            ([10], 15),
            ([-5, 0, 3, 7, 12], -10),
            ([-5, 0, 3, 7, 12], 4),
            ([-5, 0, 3, 7, 12], 20),
        ]
        for values, target in cases:
            with self.subTest(values=values, target=target):
                result = binary_search(values, target)
                self.assertIsNone(result)

    def test_single_element_found(self):
        values = [42]
        index = binary_search(values, 42)
        self.assertEqual(index, 0)
        self.assertEqual(values[index], 42)

if __name__ == "__main__":
    unittest.main()