import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_database_limit_14(self):
        r = simulate({'ticks': 5, 'traffic': 30, 'workers': 4, 'capacity': 10, 'db_capacity': 14, 'cache': 0, 'queue_limit': 5000})
        self.assertEqual(r['completed'], 70)
        self.assertEqual(r['pending'], 80)
        self.assertEqual(r['database'], 100.0)
        self.assertEqual(r['cache_hits'], 0)
        self.assertEqual(r['dropped'], 0)
        self.assertTrue(any('Database saturation' in x for x in r['recommendations']))

