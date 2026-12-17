import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_validation_db_capacity_above_maximum(self):
        with self.assertRaises(ValueError):
            Config.parse({'db_capacity': 1001})

