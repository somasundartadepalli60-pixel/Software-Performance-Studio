import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_validation_seed_above_maximum(self):
        with self.assertRaises(ValueError):
            Config.parse({'seed': 2147483648})

