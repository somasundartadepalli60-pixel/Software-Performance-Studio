import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_validation_max_workers_boolean(self):
        with self.assertRaises(ValueError):
            Config.parse({'max_workers': True})

