import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_traffic_random_50(self):
        r = simulate({'ticks': 20, 'traffic': 50, 'workers': 10, 'max_workers': 10, 'capacity': 100, 'cache': 100, 'pattern': 'random', 'seed': 42})
        arrivals = [x['arrivals'] for x in r['timeline']]
        self.assertEqual(r['completed'], r['total'])
        self.assertEqual(r['dropped'], 0)
        self.assertEqual(r['pending'], 0)
        self.assertTrue(all(0 <= x <= 100 for x in arrivals))
        self.assertEqual(r, simulate({'ticks': 20, 'traffic': 50, 'workers': 10, 'max_workers': 10, 'capacity': 100, 'cache': 100, 'pattern': 'random', 'seed': 42}))

