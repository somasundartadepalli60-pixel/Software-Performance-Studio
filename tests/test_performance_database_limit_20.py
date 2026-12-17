import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_database_limit_20(self):
        r = simulate({'ticks': 5, 'traffic': 30, 'workers': 4, 'capacity': 10, 'db_capacity': 20, 'cache': 0, 'queue_limit': 5000})
        self.assertEqual(r['completed'], 100)
        self.assertEqual(r['pending'], 50)
        self.assertEqual(r['database'], 100.0)
        self.assertEqual(r['cache_hits'], 0)
        self.assertEqual(r['dropped'], 0)
        self.assertTrue(any('Database saturation' in x for x in r['recommendations']))

