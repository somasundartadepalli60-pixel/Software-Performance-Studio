import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_validation_traffic_below_minimum(self):
        with self.assertRaises(ValueError):
            Config.parse({'traffic': -1})

