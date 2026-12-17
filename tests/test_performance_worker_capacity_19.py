import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_worker_capacity_19(self):
        r = simulate({'ticks': 5, 'workers': 19, 'max_workers': 19, 'capacity': 5, 'traffic': 95, 'cache': 100, 'autoscale': False})
        self.assertEqual(r['throughput'], 95)
        self.assertEqual(r['completed'], 475)
        self.assertEqual(r['cpu'], 100.0)
        self.assertEqual(r['pending'], 0)
        self.assertEqual(r['dropped'], 0)
        self.assertEqual(r['mean_latency'], 1.0)

