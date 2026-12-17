import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_validation_capacity_boolean(self):
        with self.assertRaises(ValueError):
            Config.parse({'capacity': True})

