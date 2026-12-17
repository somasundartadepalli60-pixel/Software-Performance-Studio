import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_traffic_ramp_10(self):
        r = simulate({'ticks': 20, 'traffic': 10, 'workers': 10, 'max_workers': 10, 'capacity': 100, 'cache': 100, 'pattern': 'ramp', 'seed': 42})
        arrivals = [x['arrivals'] for x in r['timeline']]
        self.assertEqual(r['completed'], r['total'])
        self.assertEqual(r['dropped'], 0)
        self.assertEqual(r['pending'], 0)
        self.assertEqual(arrivals, [10 * (t+1) // 20 for t in range(20)])

