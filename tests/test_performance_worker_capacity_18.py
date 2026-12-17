import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_worker_capacity_18(self):
        r = simulate({'ticks': 5, 'workers': 18, 'max_workers': 18, 'capacity': 5, 'traffic': 90, 'cache': 100, 'autoscale': False})
        self.assertEqual(r['throughput'], 90)
        self.assertEqual(r['completed'], 450)
        self.assertEqual(r['cpu'], 100.0)
        self.assertEqual(r['pending'], 0)
        self.assertEqual(r['dropped'], 0)
        self.assertEqual(r['mean_latency'], 1.0)

