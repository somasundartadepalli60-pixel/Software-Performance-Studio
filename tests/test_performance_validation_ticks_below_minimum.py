import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_validation_ticks_below_minimum(self):
        with self.assertRaises(ValueError):
            Config.parse({'ticks': 0})

