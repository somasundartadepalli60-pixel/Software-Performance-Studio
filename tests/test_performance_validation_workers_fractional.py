import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_validation_workers_fractional(self):
        with self.assertRaises(ValueError):
            Config.parse({'workers': 1.5})

