import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_worker_capacity_5(self):
        r = simulate({'ticks': 5, 'workers': 5, 'max_workers': 5, 'capacity': 5, 'traffic': 25, 'cache': 100, 'autoscale': False})
        self.assertEqual(r['throughput'], 25)
        self.assertEqual(r['completed'], 125)
        self.assertEqual(r['cpu'], 100.0)
        self.assertEqual(r['pending'], 0)
        self.assertEqual(r['dropped'], 0)
        self.assertEqual(r['mean_latency'], 1.0)

