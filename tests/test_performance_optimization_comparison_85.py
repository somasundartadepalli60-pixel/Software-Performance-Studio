import unittest
from engine import Config, simulate, compare, percentile


class PerformanceRegression(unittest.TestCase):
    def test_optimization_comparison_85(self):
        config = {'ticks': 10, 'traffic': 85, 'workers': 2, 'capacity': 10, 'db_capacity': 5, 'cache': 0, 'max_workers': 8}
        r = compare(config)
        self.assertEqual(set(r), {'Baseline', 'Caching', 'More workers', 'Database tuning', 'Autoscaling'})
        self.assertEqual(r['Baseline'], simulate(config))
        self.assertEqual(r['Caching']['config']['cache'], 60)
        self.assertEqual(r['More workers']['config']['workers'], 4)
        self.assertEqual(r['Database tuning']['config']['db_capacity'], 10)
        self.assertTrue(r['Autoscaling']['config']['autoscale'])
        self.assertGreaterEqual(r['Database tuning']['completed'], r['Baseline']['completed'])

