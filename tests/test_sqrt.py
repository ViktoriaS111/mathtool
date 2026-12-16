import unittest
from calc.equation import solve

class TestKv(unittest.TestCase):
    def testt(self):
        roots = [-1]
        res = solve(1, 2, 1)
        self.assertEqual(res[2], roots)
