import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_cache_bypass_18(self):
        r = simulate({'ticks': 4, 'traffic': 18, 'workers': 2, 'capacity': 10, 'cache': 100, 'db_capacity': 1})
        self.assertEqual(r['completed'], 72)
        self.assertEqual(r['cache_hits'], r['completed'])
        self.assertEqual(r['database'], 0.0)
        self.assertEqual(r['p95'], 1)
        self.assertEqual(r['pending'], 0)

