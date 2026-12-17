import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_autoscale_limit_12(self):
        r = simulate({'ticks': 25, 'traffic': 500, 'workers': 1, 'max_workers': 12, 'capacity': 10, 'cache': 100, 'autoscale': True, 'queue_limit': 5000})
        expected = [min(t + 2, 12) for t in range(25)]
        self.assertEqual([x['workers'] for x in r['timeline']], expected)
        self.assertEqual(r['worker_ticks'], sum(expected))
        self.assertEqual(r['timeline'][-1]['workers'], 12)
        self.assertEqual(r['completed'], 10 * sum(expected))

