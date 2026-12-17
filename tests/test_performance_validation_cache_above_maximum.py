import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_validation_cache_above_maximum(self):
        with self.assertRaises(ValueError):
            Config.parse({'cache': 101})

