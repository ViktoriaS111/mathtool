import unittest
from calc.sorting import *

METHODS = [
    bubble,
    selection,
    insertion,
    counting,
    quick,
    merge,
    heap
]

class TestSortingMethods(unittest.TestCase):
    def test_all_methods(self):
        test_cases = [
            [5, 2, 8, 1, 9, 2, 5, 3],
            [42],
            [1, 2, 3, 4, 5, 6, 7],
            [9, 8, 7, 6, 5, 4, 3, 2, 1],
        ]
        for method in METHODS:
            for descending in (False, True):
                for original in test_cases:
                    with self.subTest(
                        method=method,
                        descending=descending,
                        original=original,
                        ):
                        values = original[:]
                        result = method(values, descending=descending)
                        self.assertIsNone(result)
                        self.assertEqual(
                            values,
                            sorted(original, reverse=descending),
                            )

if __name__ == "__main__":
    unittest.main()