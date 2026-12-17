import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_percentile_2_0_5(self):
        values = [2, 1]
        self.assertEqual(percentile(values, 0.5), 1)
        self.assertEqual(values, [2, 1])

