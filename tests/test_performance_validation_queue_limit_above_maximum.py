import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_validation_queue_limit_above_maximum(self):
        with self.assertRaises(ValueError):
            Config.parse({'queue_limit': 5001})

