import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_percentile_10_0_95(self):
        values = [10, 9, 8, 7, 6, 5, 4, 3, 2, 1]
        self.assertEqual(percentile(values, 0.95), 10)
        self.assertEqual(values, [10, 9, 8, 7, 6, 5, 4, 3, 2, 1])

