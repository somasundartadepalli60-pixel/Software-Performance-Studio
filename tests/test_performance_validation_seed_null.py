import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_validation_seed_null(self):
        with self.assertRaises(ValueError):
            Config.parse({'seed': None})

