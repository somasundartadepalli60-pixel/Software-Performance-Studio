import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_traffic_burst_20(self):
        r = simulate({'ticks': 20, 'traffic': 20, 'workers': 10, 'max_workers': 10, 'capacity': 100, 'cache': 100, 'pattern': 'burst', 'seed': 42})
        arrivals = [x['arrivals'] for x in r['timeline']]
        self.assertEqual(r['completed'], r['total'])
        self.assertEqual(r['dropped'], 0)
        self.assertEqual(r['pending'], 0)
        self.assertEqual(arrivals, [20 * (3 if t % 10 in (4,5,6) else 1) for t in range(20)])

