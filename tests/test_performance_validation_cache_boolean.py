import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_validation_cache_boolean(self):
        with self.assertRaises(ValueError):
            Config.parse({'cache': True})

