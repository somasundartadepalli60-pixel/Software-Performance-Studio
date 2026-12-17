import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_validation_ticks_boolean(self):
        with self.assertRaises(ValueError):
            Config.parse({'ticks': True})

