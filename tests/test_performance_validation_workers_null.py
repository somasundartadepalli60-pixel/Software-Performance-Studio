import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_validation_workers_null(self):
        with self.assertRaises(ValueError):
            Config.parse({'workers': None})

