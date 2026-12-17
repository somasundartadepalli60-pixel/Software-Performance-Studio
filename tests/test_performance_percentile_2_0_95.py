import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_percentile_2_0_95(self):
        values = [2, 1]
        self.assertEqual(percentile(values, 0.95), 2)
        self.assertEqual(values, [2, 1])

