import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_worker_capacity_7(self):
        r = simulate({'ticks': 5, 'workers': 7, 'max_workers': 7, 'capacity': 5, 'traffic': 35, 'cache': 100, 'autoscale': False})
        self.assertEqual(r['throughput'], 35)
        self.assertEqual(r['completed'], 175)
        self.assertEqual(r['cpu'], 100.0)
        self.assertEqual(r['pending'], 0)
        self.assertEqual(r['dropped'], 0)
        self.assertEqual(r['mean_latency'], 1.0)

