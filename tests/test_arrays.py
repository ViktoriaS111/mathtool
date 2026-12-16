import unittest
from calc.arrays import shuffle

class ShuffleTests(unittest.TestCase):
    def test_composition(self):
        original = [2, 2, -1, 5]
        values = original[:]
        result = shuffle(values, seed=1)
        self.assertIsNone(result)
        self.assertEqual(sorted(values), sorted(original))

    def test_edge_cases(self):
        cases = [
            [],
            [-5],
            [-3, -3, -3, -3],
            [2, 2, -1, 5, -1, 2],
        ]
        for original in cases:
            with self.subTest(original=original):
                values = original[:]
                result = shuffle(values, seed=1)
                self.assertIsNone(result)
                self.assertEqual(sorted(values), sorted(original))

    def test_same_seed_reproducibility(self):
        original = [10, -4, 7, 0, 15, -4, 22, 8]
        values1 = original[:]
        values2 = original[:]

        res1 = shuffle(values1, seed=42)
        res2 = shuffle(values2, seed=42)

        self.assertIsNone(res1)
        self.assertIsNone(res2)
        self.assertEqual(values1, values2)
        self.assertEqual(sorted(values1), sorted(original))

if __name__ == "__main__":
    unittest.main()