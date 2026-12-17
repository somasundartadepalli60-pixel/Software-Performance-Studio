import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_percentile_1_0_95(self):
        values = [1]
        self.assertEqual(percentile(values, 0.95), 1)
        self.assertEqual(values, [1])

