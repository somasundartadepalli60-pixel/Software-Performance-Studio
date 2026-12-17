import unittest
from engine import simulate, compare

class EngineTests(unittest.TestCase):
    def test_idle(self):
        r=simulate({'traffic':0})
        self.assertEqual((r['total'],r['p95'],r['cpu']),(0,0,0))
    def test_no_loss(self):
        r=simulate({'traffic':1})
        self.assertEqual(r['completed'],r['total'])
    def test_cache_bypasses_database(self):
        r=simulate({'cache':100,'db_capacity':1})
        self.assertEqual(r['completed'],r['total'])
        self.assertEqual(r['database'],0)
    def test_scaling(self):
        r=simulate({'autoscale':True,'traffic':80,'cache':100})
        self.assertGreater(r['timeline'][-1]['workers'],3)
    def test_invalid(self):
        for data in ({'ticks':0},{'traffic':True},{'cache':101},{'workers':9},{'pattern':'bad'},{'unknown':1}):
            with self.subTest(data=data), self.assertRaises(ValueError):
                simulate(data)
    def test_compare(self):
        r=compare({'traffic':40})
        self.assertEqual(len(r),5)
        self.assertGreater(r['Caching']['completed'],r['Baseline']['completed'])
    def test_replay(self):
        self.assertEqual(simulate({'pattern':'random'}),simulate({'pattern':'random'}))
