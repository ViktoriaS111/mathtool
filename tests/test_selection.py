import unittest
from calc.selection import statistic

class StatisticTests(unittest.TestCase):
    def test_duplicates(self):
        values = [5, 2, 2, 9]
        self.assertEqual(statistic(values, 2, seed=1), 2)

    def test_invalid_rank(self):
        with self.assertRaises(ValueError):
            statistic([1, 2, 3], 0)

    def test_specific_array_and_ranks(self):
        original = [12, 71, 35, 80, 61, 50, 87, 11, 20]
        cases = [
            (1, 11),
            (4, 35),
            (9, 87),
        ]
        for k, expected in cases:
            with self.subTest(k=k):
                values = original[:]
                result = statistic(values, k, seed=42)
                self.assertEqual(result, expected)
                self.assertEqual(sorted(values), sorted(original))

    def test_edge_cases(self):
        arrays = [
            [2],
            [3, 1],
            [1, 2, 3, 4, 5],
            [-10, -50, -3, -20],
            [2, 2, 2, 2],
            [1, 3, 2, 3, 1]
            ]
        for original in arrays:
            expected_sorted = sorted(original)
            for k in range(1, len(original) + 1):
                with self.subTest(array=original, k=k):
                    values = original[:]
                    result = statistic(values, k, seed=1)
                    self.assertEqual(result, expected_sorted[k - 1])
                    self.assertEqual(sorted(values), expected_sorted)

    def test_invalid_inputs_raise_value_error(self):
        invalid_cases = [
            ([], 1),
            ([1, 2, 3], 0),
            ([1, 2, 3], -2),
            ([1, 2, 3], 4),
            ([1, 2, 3], 1.5),
            ([1, 2, 3], True),
        ]
        for values, k in invalid_cases:
            with self.subTest(values=values, k=k):
                with self.assertRaises(ValueError):
                    statistic(values[:], k)

    def test_multiple_arrays_and_seeds(self):
        arrays = [
            [3, 4, -34, 32],
            [-5, 0, 12, -2, 7],
            [2, 90, 3, -12, 3]
        ]
        seeds = [0, 1, 7, 42, 999]

        for original in arrays:
            expected = sorted(original)
            for seed in seeds:
                for k in range(1, len(original) + 1):
                    with self.subTest(array=original, seed=seed, k=k):
                        values = original[:]
                        result = statistic(values, k, seed=seed)
                        self.assertEqual(result, expected[k - 1])
                        self.assertEqual(sorted(values), expected)

if __name__ == "__main__":
    unittest.main()