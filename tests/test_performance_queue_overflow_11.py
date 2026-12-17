import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_queue_overflow_11(self):
        r = simulate({'ticks': 1, 'traffic': 50, 'workers': 1, 'capacity': 5, 'queue_limit': 11, 'cache': 100})
        self.assertEqual(r['completed'], 5)
        self.assertEqual(r['pending'], 11)
        self.assertEqual(r['dropped'], 34)
        self.assertEqual(r['timeline'][0]['queued'], 11)
        self.assertTrue(any('Backlog detected' in x for x in r['recommendations']))

