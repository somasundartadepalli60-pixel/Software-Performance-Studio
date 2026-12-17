import unittest
from engine import simulate

class WorkloadBenchmarks(unittest.TestCase):
    def test_workload_0200(self):
        config = {'ticks': 14, 'traffic': 1, 'workers': 6, 'capacity': 3, 'queue_limit': 28, 'cache': 100, 'db_capacity': 54, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 200}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0201(self):
        config = {'ticks': 12, 'traffic': 67, 'workers': 4, 'capacity': 15, 'queue_limit': 25, 'cache': 25, 'db_capacity': 52, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 201}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0202(self):
        config = {'ticks': 5, 'traffic': 38, 'workers': 3, 'capacity': 4, 'queue_limit': 12, 'cache': 25, 'db_capacity': 46, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 202}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0203(self):
        config = {'ticks': 14, 'traffic': 34, 'workers': 6, 'capacity': 3, 'queue_limit': 16, 'cache': 0, 'db_capacity': 45, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 203}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0204(self):
        config = {'ticks': 1, 'traffic': 66, 'workers': 8, 'capacity': 10, 'queue_limit': 23, 'cache': 25, 'db_capacity': 38, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 204}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0205(self):
        config = {'ticks': 13, 'traffic': 13, 'workers': 1, 'capacity': 11, 'queue_limit': 5, 'cache': 0, 'db_capacity': 45, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 205}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0206(self):
        config = {'ticks': 1, 'traffic': 60, 'workers': 1, 'capacity': 11, 'queue_limit': 39, 'cache': 100, 'db_capacity': 22, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 206}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0207(self):
        config = {'ticks': 15, 'traffic': 4, 'workers': 2, 'capacity': 8, 'queue_limit': 18, 'cache': 0, 'db_capacity': 21, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 207}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0208(self):
        config = {'ticks': 10, 'traffic': 24, 'workers': 6, 'capacity': 14, 'queue_limit': 29, 'cache': 25, 'db_capacity': 24, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 208}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0209(self):
        config = {'ticks': 5, 'traffic': 23, 'workers': 4, 'capacity': 5, 'queue_limit': 14, 'cache': 50, 'db_capacity': 10, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 209}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0210(self):
        config = {'ticks': 7, 'traffic': 65, 'workers': 3, 'capacity': 9, 'queue_limit': 42, 'cache': 25, 'db_capacity': 51, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 210}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0211(self):
        config = {'ticks': 5, 'traffic': 64, 'workers': 6, 'capacity': 8, 'queue_limit': 40, 'cache': 100, 'db_capacity': 49, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 211}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0212(self):
        config = {'ticks': 10, 'traffic': 24, 'workers': 7, 'capacity': 7, 'queue_limit': 32, 'cache': 0, 'db_capacity': 40, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 212}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0213(self):
        config = {'ticks': 11, 'traffic': 29, 'workers': 3, 'capacity': 1, 'queue_limit': 60, 'cache': 100, 'db_capacity': 2, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 213}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0214(self):
        config = {'ticks': 3, 'traffic': 11, 'workers': 3, 'capacity': 10, 'queue_limit': 35, 'cache': 0, 'db_capacity': 37, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 214}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0215(self):
        config = {'ticks': 3, 'traffic': 28, 'workers': 3, 'capacity': 14, 'queue_limit': 46, 'cache': 100, 'db_capacity': 37, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 215}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0216(self):
        config = {'ticks': 7, 'traffic': 59, 'workers': 8, 'capacity': 9, 'queue_limit': 58, 'cache': 100, 'db_capacity': 49, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 216}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0217(self):
        config = {'ticks': 12, 'traffic': 51, 'workers': 7, 'capacity': 3, 'queue_limit': 21, 'cache': 0, 'db_capacity': 12, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 217}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0218(self):
        config = {'ticks': 5, 'traffic': 0, 'workers': 3, 'capacity': 14, 'queue_limit': 22, 'cache': 25, 'db_capacity': 15, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 218}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0219(self):
        config = {'ticks': 12, 'traffic': 3, 'workers': 3, 'capacity': 13, 'queue_limit': 53, 'cache': 100, 'db_capacity': 51, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 219}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0220(self):
        config = {'ticks': 11, 'traffic': 39, 'workers': 1, 'capacity': 4, 'queue_limit': 10, 'cache': 0, 'db_capacity': 28, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 220}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0221(self):
        config = {'ticks': 7, 'traffic': 49, 'workers': 5, 'capacity': 4, 'queue_limit': 52, 'cache': 50, 'db_capacity': 45, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 221}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0222(self):
        config = {'ticks': 13, 'traffic': 33, 'workers': 8, 'capacity': 5, 'queue_limit': 53, 'cache': 0, 'db_capacity': 16, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 222}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0223(self):
        config = {'ticks': 1, 'traffic': 57, 'workers': 2, 'capacity': 7, 'queue_limit': 2, 'cache': 25, 'db_capacity': 41, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 223}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0224(self):
        config = {'ticks': 2, 'traffic': 62, 'workers': 3, 'capacity': 14, 'queue_limit': 44, 'cache': 50, 'db_capacity': 28, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 224}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0225(self):
        config = {'ticks': 3, 'traffic': 41, 'workers': 2, 'capacity': 2, 'queue_limit': 3, 'cache': 25, 'db_capacity': 55, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 225}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0226(self):
        config = {'ticks': 3, 'traffic': 23, 'workers': 4, 'capacity': 5, 'queue_limit': 6, 'cache': 100, 'db_capacity': 22, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 226}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0227(self):
        config = {'ticks': 5, 'traffic': 62, 'workers': 8, 'capacity': 9, 'queue_limit': 14, 'cache': 0, 'db_capacity': 7, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 227}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0228(self):
        config = {'ticks': 2, 'traffic': 62, 'workers': 3, 'capacity': 2, 'queue_limit': 55, 'cache': 100, 'db_capacity': 57, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 228}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0229(self):
        config = {'ticks': 6, 'traffic': 42, 'workers': 2, 'capacity': 13, 'queue_limit': 22, 'cache': 100, 'db_capacity': 18, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 229}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0230(self):
        config = {'ticks': 14, 'traffic': 5, 'workers': 1, 'capacity': 10, 'queue_limit': 21, 'cache': 25, 'db_capacity': 46, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 230}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0231(self):
        config = {'ticks': 5, 'traffic': 59, 'workers': 2, 'capacity': 3, 'queue_limit': 55, 'cache': 25, 'db_capacity': 17, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 231}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0232(self):
        config = {'ticks': 2, 'traffic': 58, 'workers': 1, 'capacity': 14, 'queue_limit': 3, 'cache': 100, 'db_capacity': 8, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 232}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0233(self):
        config = {'ticks': 4, 'traffic': 53, 'workers': 4, 'capacity': 8, 'queue_limit': 17, 'cache': 100, 'db_capacity': 60, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 233}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0234(self):
        config = {'ticks': 14, 'traffic': 59, 'workers': 8, 'capacity': 11, 'queue_limit': 7, 'cache': 25, 'db_capacity': 17, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 234}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0235(self):
        config = {'ticks': 2, 'traffic': 12, 'workers': 8, 'capacity': 11, 'queue_limit': 14, 'cache': 100, 'db_capacity': 28, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 235}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0236(self):
        config = {'ticks': 10, 'traffic': 7, 'workers': 6, 'capacity': 9, 'queue_limit': 49, 'cache': 50, 'db_capacity': 27, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 236}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0237(self):
        config = {'ticks': 7, 'traffic': 30, 'workers': 8, 'capacity': 13, 'queue_limit': 15, 'cache': 0, 'db_capacity': 5, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 237}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0238(self):
        config = {'ticks': 6, 'traffic': 40, 'workers': 1, 'capacity': 10, 'queue_limit': 4, 'cache': 0, 'db_capacity': 12, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 238}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0239(self):
        config = {'ticks': 8, 'traffic': 39, 'workers': 8, 'capacity': 8, 'queue_limit': 8, 'cache': 50, 'db_capacity': 26, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 239}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0240(self):
        config = {'ticks': 13, 'traffic': 66, 'workers': 5, 'capacity': 3, 'queue_limit': 26, 'cache': 50, 'db_capacity': 48, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 240}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0241(self):
        config = {'ticks': 9, 'traffic': 32, 'workers': 1, 'capacity': 4, 'queue_limit': 55, 'cache': 50, 'db_capacity': 24, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 241}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0242(self):
        config = {'ticks': 9, 'traffic': 15, 'workers': 3, 'capacity': 13, 'queue_limit': 27, 'cache': 100, 'db_capacity': 25, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 242}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0243(self):
        config = {'ticks': 8, 'traffic': 18, 'workers': 1, 'capacity': 7, 'queue_limit': 44, 'cache': 50, 'db_capacity': 19, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 243}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0244(self):
        config = {'ticks': 6, 'traffic': 58, 'workers': 6, 'capacity': 6, 'queue_limit': 34, 'cache': 25, 'db_capacity': 25, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 244}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0245(self):
        config = {'ticks': 5, 'traffic': 0, 'workers': 5, 'capacity': 10, 'queue_limit': 27, 'cache': 50, 'db_capacity': 14, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 245}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0246(self):
        config = {'ticks': 8, 'traffic': 30, 'workers': 7, 'capacity': 7, 'queue_limit': 48, 'cache': 50, 'db_capacity': 58, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 246}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0247(self):
        config = {'ticks': 6, 'traffic': 18, 'workers': 6, 'capacity': 10, 'queue_limit': 6, 'cache': 25, 'db_capacity': 51, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 247}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0248(self):
        config = {'ticks': 8, 'traffic': 62, 'workers': 7, 'capacity': 10, 'queue_limit': 30, 'cache': 50, 'db_capacity': 2, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 248}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0249(self):
        config = {'ticks': 14, 'traffic': 10, 'workers': 5, 'capacity': 5, 'queue_limit': 24, 'cache': 50, 'db_capacity': 52, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 249}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0250(self):
        config = {'ticks': 11, 'traffic': 16, 'workers': 1, 'capacity': 12, 'queue_limit': 14, 'cache': 100, 'db_capacity': 8, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 250}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0251(self):
        config = {'ticks': 11, 'traffic': 5, 'workers': 7, 'capacity': 5, 'queue_limit': 38, 'cache': 50, 'db_capacity': 20, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 251}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0252(self):
        config = {'ticks': 3, 'traffic': 51, 'workers': 4, 'capacity': 11, 'queue_limit': 59, 'cache': 50, 'db_capacity': 34, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 252}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0253(self):
        config = {'ticks': 7, 'traffic': 48, 'workers': 1, 'capacity': 6, 'queue_limit': 15, 'cache': 100, 'db_capacity': 48, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 253}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0254(self):
        config = {'ticks': 1, 'traffic': 25, 'workers': 6, 'capacity': 6, 'queue_limit': 47, 'cache': 50, 'db_capacity': 50, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 254}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0255(self):
        config = {'ticks': 8, 'traffic': 65, 'workers': 4, 'capacity': 14, 'queue_limit': 19, 'cache': 100, 'db_capacity': 35, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 255}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0256(self):
        config = {'ticks': 9, 'traffic': 12, 'workers': 8, 'capacity': 3, 'queue_limit': 7, 'cache': 50, 'db_capacity': 10, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 256}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0257(self):
        config = {'ticks': 13, 'traffic': 67, 'workers': 1, 'capacity': 3, 'queue_limit': 32, 'cache': 25, 'db_capacity': 14, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 257}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0258(self):
        config = {'ticks': 10, 'traffic': 54, 'workers': 3, 'capacity': 14, 'queue_limit': 42, 'cache': 25, 'db_capacity': 43, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 258}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0259(self):
        config = {'ticks': 4, 'traffic': 1, 'workers': 8, 'capacity': 1, 'queue_limit': 3, 'cache': 25, 'db_capacity': 60, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 259}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0260(self):
        config = {'ticks': 9, 'traffic': 13, 'workers': 7, 'capacity': 14, 'queue_limit': 28, 'cache': 50, 'db_capacity': 34, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 260}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0261(self):
        config = {'ticks': 2, 'traffic': 10, 'workers': 7, 'capacity': 5, 'queue_limit': 37, 'cache': 100, 'db_capacity': 8, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 261}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0262(self):
        config = {'ticks': 14, 'traffic': 43, 'workers': 5, 'capacity': 1, 'queue_limit': 51, 'cache': 25, 'db_capacity': 37, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 262}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0263(self):
        config = {'ticks': 2, 'traffic': 33, 'workers': 4, 'capacity': 12, 'queue_limit': 36, 'cache': 0, 'db_capacity': 8, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 263}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0264(self):
        config = {'ticks': 4, 'traffic': 47, 'workers': 7, 'capacity': 6, 'queue_limit': 59, 'cache': 100, 'db_capacity': 57, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 264}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0265(self):
        config = {'ticks': 5, 'traffic': 70, 'workers': 8, 'capacity': 8, 'queue_limit': 50, 'cache': 50, 'db_capacity': 5, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 265}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0266(self):
        config = {'ticks': 15, 'traffic': 44, 'workers': 1, 'capacity': 4, 'queue_limit': 26, 'cache': 100, 'db_capacity': 7, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 266}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0267(self):
        config = {'ticks': 1, 'traffic': 16, 'workers': 8, 'capacity': 15, 'queue_limit': 7, 'cache': 50, 'db_capacity': 8, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 267}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0268(self):
        config = {'ticks': 13, 'traffic': 17, 'workers': 7, 'capacity': 10, 'queue_limit': 49, 'cache': 50, 'db_capacity': 7, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 268}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0269(self):
        config = {'ticks': 3, 'traffic': 39, 'workers': 2, 'capacity': 6, 'queue_limit': 47, 'cache': 0, 'db_capacity': 40, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 269}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0270(self):
        config = {'ticks': 2, 'traffic': 55, 'workers': 7, 'capacity': 2, 'queue_limit': 44, 'cache': 25, 'db_capacity': 31, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 270}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0271(self):
        config = {'ticks': 7, 'traffic': 62, 'workers': 8, 'capacity': 15, 'queue_limit': 43, 'cache': 25, 'db_capacity': 55, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 271}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0272(self):
        config = {'ticks': 3, 'traffic': 21, 'workers': 5, 'capacity': 11, 'queue_limit': 15, 'cache': 50, 'db_capacity': 13, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 272}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0273(self):
        config = {'ticks': 14, 'traffic': 62, 'workers': 6, 'capacity': 13, 'queue_limit': 2, 'cache': 0, 'db_capacity': 27, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 273}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0274(self):
        config = {'ticks': 12, 'traffic': 41, 'workers': 5, 'capacity': 14, 'queue_limit': 19, 'cache': 50, 'db_capacity': 12, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 274}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0275(self):
        config = {'ticks': 8, 'traffic': 3, 'workers': 1, 'capacity': 2, 'queue_limit': 19, 'cache': 100, 'db_capacity': 30, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 275}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0276(self):
        config = {'ticks': 11, 'traffic': 38, 'workers': 5, 'capacity': 3, 'queue_limit': 23, 'cache': 0, 'db_capacity': 24, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 276}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0277(self):
        config = {'ticks': 11, 'traffic': 11, 'workers': 4, 'capacity': 1, 'queue_limit': 40, 'cache': 0, 'db_capacity': 53, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 277}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0278(self):
        config = {'ticks': 11, 'traffic': 15, 'workers': 6, 'capacity': 13, 'queue_limit': 19, 'cache': 100, 'db_capacity': 27, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 278}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0279(self):
        config = {'ticks': 4, 'traffic': 60, 'workers': 2, 'capacity': 15, 'queue_limit': 52, 'cache': 50, 'db_capacity': 6, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 279}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0280(self):
        config = {'ticks': 1, 'traffic': 18, 'workers': 3, 'capacity': 4, 'queue_limit': 7, 'cache': 0, 'db_capacity': 54, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 280}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0281(self):
        config = {'ticks': 12, 'traffic': 67, 'workers': 1, 'capacity': 7, 'queue_limit': 43, 'cache': 50, 'db_capacity': 16, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 281}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0282(self):
        config = {'ticks': 5, 'traffic': 13, 'workers': 5, 'capacity': 12, 'queue_limit': 4, 'cache': 50, 'db_capacity': 51, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 282}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0283(self):
        config = {'ticks': 3, 'traffic': 29, 'workers': 8, 'capacity': 11, 'queue_limit': 14, 'cache': 25, 'db_capacity': 40, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 283}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0284(self):
        config = {'ticks': 11, 'traffic': 37, 'workers': 5, 'capacity': 4, 'queue_limit': 42, 'cache': 100, 'db_capacity': 2, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 284}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0285(self):
        config = {'ticks': 15, 'traffic': 51, 'workers': 8, 'capacity': 15, 'queue_limit': 21, 'cache': 25, 'db_capacity': 29, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 285}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0286(self):
        config = {'ticks': 9, 'traffic': 46, 'workers': 3, 'capacity': 4, 'queue_limit': 9, 'cache': 50, 'db_capacity': 54, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 286}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0287(self):
        config = {'ticks': 1, 'traffic': 26, 'workers': 8, 'capacity': 15, 'queue_limit': 10, 'cache': 50, 'db_capacity': 44, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 287}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0288(self):
        config = {'ticks': 9, 'traffic': 7, 'workers': 3, 'capacity': 13, 'queue_limit': 13, 'cache': 0, 'db_capacity': 22, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 288}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0289(self):
        config = {'ticks': 8, 'traffic': 40, 'workers': 4, 'capacity': 1, 'queue_limit': 32, 'cache': 25, 'db_capacity': 57, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 289}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0290(self):
        config = {'ticks': 6, 'traffic': 17, 'workers': 2, 'capacity': 12, 'queue_limit': 56, 'cache': 100, 'db_capacity': 46, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 290}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0291(self):
        config = {'ticks': 14, 'traffic': 54, 'workers': 1, 'capacity': 15, 'queue_limit': 49, 'cache': 100, 'db_capacity': 50, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 291}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0292(self):
        config = {'ticks': 6, 'traffic': 59, 'workers': 3, 'capacity': 4, 'queue_limit': 15, 'cache': 0, 'db_capacity': 20, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 292}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0293(self):
        config = {'ticks': 13, 'traffic': 11, 'workers': 3, 'capacity': 11, 'queue_limit': 38, 'cache': 100, 'db_capacity': 48, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 293}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0294(self):
        config = {'ticks': 7, 'traffic': 34, 'workers': 3, 'capacity': 15, 'queue_limit': 45, 'cache': 0, 'db_capacity': 11, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 294}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0295(self):
        config = {'ticks': 5, 'traffic': 17, 'workers': 4, 'capacity': 8, 'queue_limit': 47, 'cache': 100, 'db_capacity': 6, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 295}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0296(self):
        config = {'ticks': 14, 'traffic': 1, 'workers': 2, 'capacity': 15, 'queue_limit': 43, 'cache': 50, 'db_capacity': 32, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 296}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0297(self):
        config = {'ticks': 2, 'traffic': 14, 'workers': 7, 'capacity': 8, 'queue_limit': 26, 'cache': 100, 'db_capacity': 48, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 297}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0298(self):
        config = {'ticks': 7, 'traffic': 21, 'workers': 1, 'capacity': 9, 'queue_limit': 53, 'cache': 100, 'db_capacity': 6, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 298}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0299(self):
        config = {'ticks': 3, 'traffic': 34, 'workers': 6, 'capacity': 2, 'queue_limit': 37, 'cache': 100, 'db_capacity': 3, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 299}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0300(self):
        config = {'ticks': 11, 'traffic': 40, 'workers': 8, 'capacity': 13, 'queue_limit': 23, 'cache': 100, 'db_capacity': 54, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 300}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0301(self):
        config = {'ticks': 8, 'traffic': 43, 'workers': 2, 'capacity': 10, 'queue_limit': 11, 'cache': 0, 'db_capacity': 53, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 301}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0302(self):
        config = {'ticks': 11, 'traffic': 45, 'workers': 4, 'capacity': 6, 'queue_limit': 6, 'cache': 0, 'db_capacity': 10, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 302}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0303(self):
        config = {'ticks': 1, 'traffic': 62, 'workers': 4, 'capacity': 14, 'queue_limit': 54, 'cache': 100, 'db_capacity': 28, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 303}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0304(self):
        config = {'ticks': 8, 'traffic': 2, 'workers': 4, 'capacity': 3, 'queue_limit': 32, 'cache': 100, 'db_capacity': 47, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 304}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0305(self):
        config = {'ticks': 13, 'traffic': 14, 'workers': 8, 'capacity': 14, 'queue_limit': 3, 'cache': 50, 'db_capacity': 51, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 305}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0306(self):
        config = {'ticks': 10, 'traffic': 64, 'workers': 1, 'capacity': 11, 'queue_limit': 40, 'cache': 100, 'db_capacity': 36, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 306}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0307(self):
        config = {'ticks': 15, 'traffic': 54, 'workers': 5, 'capacity': 2, 'queue_limit': 47, 'cache': 25, 'db_capacity': 24, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 307}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0308(self):
        config = {'ticks': 15, 'traffic': 30, 'workers': 2, 'capacity': 2, 'queue_limit': 30, 'cache': 100, 'db_capacity': 28, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 308}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0309(self):
        config = {'ticks': 7, 'traffic': 22, 'workers': 2, 'capacity': 8, 'queue_limit': 49, 'cache': 0, 'db_capacity': 4, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 309}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0310(self):
        config = {'ticks': 8, 'traffic': 21, 'workers': 1, 'capacity': 7, 'queue_limit': 26, 'cache': 50, 'db_capacity': 51, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 310}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0311(self):
        config = {'ticks': 5, 'traffic': 63, 'workers': 8, 'capacity': 6, 'queue_limit': 31, 'cache': 50, 'db_capacity': 11, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 311}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0312(self):
        config = {'ticks': 13, 'traffic': 8, 'workers': 1, 'capacity': 9, 'queue_limit': 33, 'cache': 100, 'db_capacity': 34, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 312}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0313(self):
        config = {'ticks': 2, 'traffic': 63, 'workers': 8, 'capacity': 4, 'queue_limit': 31, 'cache': 50, 'db_capacity': 54, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 313}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0314(self):
        config = {'ticks': 1, 'traffic': 18, 'workers': 8, 'capacity': 3, 'queue_limit': 60, 'cache': 25, 'db_capacity': 34, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 314}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0315(self):
        config = {'ticks': 8, 'traffic': 43, 'workers': 1, 'capacity': 5, 'queue_limit': 33, 'cache': 50, 'db_capacity': 3, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 315}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0316(self):
        config = {'ticks': 5, 'traffic': 39, 'workers': 8, 'capacity': 4, 'queue_limit': 1, 'cache': 25, 'db_capacity': 38, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 316}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0317(self):
        config = {'ticks': 15, 'traffic': 66, 'workers': 6, 'capacity': 7, 'queue_limit': 33, 'cache': 25, 'db_capacity': 41, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 317}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0318(self):
        config = {'ticks': 4, 'traffic': 3, 'workers': 2, 'capacity': 6, 'queue_limit': 14, 'cache': 50, 'db_capacity': 46, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 318}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0319(self):
        config = {'ticks': 8, 'traffic': 48, 'workers': 8, 'capacity': 5, 'queue_limit': 0, 'cache': 100, 'db_capacity': 32, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 319}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0320(self):
        config = {'ticks': 4, 'traffic': 11, 'workers': 8, 'capacity': 14, 'queue_limit': 2, 'cache': 100, 'db_capacity': 12, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 320}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0321(self):
        config = {'ticks': 15, 'traffic': 21, 'workers': 5, 'capacity': 11, 'queue_limit': 52, 'cache': 100, 'db_capacity': 58, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 321}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0322(self):
        config = {'ticks': 5, 'traffic': 12, 'workers': 2, 'capacity': 10, 'queue_limit': 25, 'cache': 50, 'db_capacity': 43, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 322}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0323(self):
        config = {'ticks': 13, 'traffic': 25, 'workers': 2, 'capacity': 11, 'queue_limit': 46, 'cache': 100, 'db_capacity': 15, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 323}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0324(self):
        config = {'ticks': 1, 'traffic': 19, 'workers': 7, 'capacity': 6, 'queue_limit': 46, 'cache': 100, 'db_capacity': 28, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 324}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0325(self):
        config = {'ticks': 13, 'traffic': 0, 'workers': 4, 'capacity': 12, 'queue_limit': 53, 'cache': 50, 'db_capacity': 34, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 325}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0326(self):
        config = {'ticks': 8, 'traffic': 6, 'workers': 5, 'capacity': 13, 'queue_limit': 4, 'cache': 100, 'db_capacity': 23, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 326}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0327(self):
        config = {'ticks': 9, 'traffic': 13, 'workers': 2, 'capacity': 7, 'queue_limit': 30, 'cache': 25, 'db_capacity': 37, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 327}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0328(self):
        config = {'ticks': 8, 'traffic': 25, 'workers': 8, 'capacity': 9, 'queue_limit': 35, 'cache': 25, 'db_capacity': 27, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 328}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0329(self):
        config = {'ticks': 10, 'traffic': 0, 'workers': 3, 'capacity': 4, 'queue_limit': 32, 'cache': 0, 'db_capacity': 28, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 329}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0330(self):
        config = {'ticks': 12, 'traffic': 45, 'workers': 6, 'capacity': 4, 'queue_limit': 39, 'cache': 50, 'db_capacity': 37, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 330}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0331(self):
        config = {'ticks': 10, 'traffic': 66, 'workers': 8, 'capacity': 5, 'queue_limit': 30, 'cache': 0, 'db_capacity': 17, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 331}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0332(self):
        config = {'ticks': 14, 'traffic': 31, 'workers': 7, 'capacity': 14, 'queue_limit': 6, 'cache': 25, 'db_capacity': 33, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 332}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0333(self):
        config = {'ticks': 9, 'traffic': 35, 'workers': 8, 'capacity': 10, 'queue_limit': 17, 'cache': 0, 'db_capacity': 49, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 333}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0334(self):
        config = {'ticks': 10, 'traffic': 57, 'workers': 1, 'capacity': 15, 'queue_limit': 53, 'cache': 100, 'db_capacity': 32, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 334}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0335(self):
        config = {'ticks': 11, 'traffic': 8, 'workers': 3, 'capacity': 1, 'queue_limit': 60, 'cache': 25, 'db_capacity': 57, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 335}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0336(self):
        config = {'ticks': 3, 'traffic': 14, 'workers': 2, 'capacity': 15, 'queue_limit': 48, 'cache': 0, 'db_capacity': 18, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 336}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0337(self):
        config = {'ticks': 2, 'traffic': 10, 'workers': 3, 'capacity': 14, 'queue_limit': 11, 'cache': 25, 'db_capacity': 41, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 337}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0338(self):
        config = {'ticks': 2, 'traffic': 32, 'workers': 5, 'capacity': 12, 'queue_limit': 32, 'cache': 0, 'db_capacity': 41, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 338}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0339(self):
        config = {'ticks': 11, 'traffic': 22, 'workers': 4, 'capacity': 4, 'queue_limit': 8, 'cache': 25, 'db_capacity': 26, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 339}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0340(self):
        config = {'ticks': 9, 'traffic': 22, 'workers': 3, 'capacity': 4, 'queue_limit': 34, 'cache': 50, 'db_capacity': 52, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 340}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0341(self):
        config = {'ticks': 3, 'traffic': 55, 'workers': 2, 'capacity': 6, 'queue_limit': 46, 'cache': 25, 'db_capacity': 57, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 341}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0342(self):
        config = {'ticks': 13, 'traffic': 43, 'workers': 3, 'capacity': 13, 'queue_limit': 52, 'cache': 25, 'db_capacity': 31, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 342}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0343(self):
        config = {'ticks': 15, 'traffic': 7, 'workers': 1, 'capacity': 7, 'queue_limit': 28, 'cache': 25, 'db_capacity': 57, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 343}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0344(self):
        config = {'ticks': 12, 'traffic': 30, 'workers': 7, 'capacity': 3, 'queue_limit': 49, 'cache': 100, 'db_capacity': 51, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 344}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0345(self):
        config = {'ticks': 5, 'traffic': 6, 'workers': 4, 'capacity': 1, 'queue_limit': 8, 'cache': 100, 'db_capacity': 47, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 345}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0346(self):
        config = {'ticks': 4, 'traffic': 18, 'workers': 7, 'capacity': 2, 'queue_limit': 3, 'cache': 25, 'db_capacity': 47, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 346}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0347(self):
        config = {'ticks': 1, 'traffic': 62, 'workers': 5, 'capacity': 13, 'queue_limit': 1, 'cache': 50, 'db_capacity': 27, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 347}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0348(self):
        config = {'ticks': 5, 'traffic': 17, 'workers': 7, 'capacity': 5, 'queue_limit': 13, 'cache': 50, 'db_capacity': 6, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 348}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0349(self):
        config = {'ticks': 5, 'traffic': 19, 'workers': 4, 'capacity': 11, 'queue_limit': 56, 'cache': 50, 'db_capacity': 60, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 349}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0350(self):
        config = {'ticks': 12, 'traffic': 34, 'workers': 3, 'capacity': 15, 'queue_limit': 35, 'cache': 0, 'db_capacity': 15, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 350}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0351(self):
        config = {'ticks': 11, 'traffic': 65, 'workers': 2, 'capacity': 10, 'queue_limit': 38, 'cache': 100, 'db_capacity': 57, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 351}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0352(self):
        config = {'ticks': 11, 'traffic': 20, 'workers': 8, 'capacity': 14, 'queue_limit': 52, 'cache': 25, 'db_capacity': 42, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 352}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0353(self):
        config = {'ticks': 6, 'traffic': 5, 'workers': 6, 'capacity': 14, 'queue_limit': 22, 'cache': 100, 'db_capacity': 35, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 353}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0354(self):
        config = {'ticks': 2, 'traffic': 12, 'workers': 2, 'capacity': 4, 'queue_limit': 22, 'cache': 0, 'db_capacity': 9, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 354}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0355(self):
        config = {'ticks': 13, 'traffic': 60, 'workers': 1, 'capacity': 15, 'queue_limit': 48, 'cache': 0, 'db_capacity': 21, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 355}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0356(self):
        config = {'ticks': 4, 'traffic': 29, 'workers': 6, 'capacity': 4, 'queue_limit': 7, 'cache': 50, 'db_capacity': 9, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 356}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0357(self):
        config = {'ticks': 6, 'traffic': 27, 'workers': 8, 'capacity': 6, 'queue_limit': 26, 'cache': 100, 'db_capacity': 60, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 357}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0358(self):
        config = {'ticks': 1, 'traffic': 62, 'workers': 6, 'capacity': 7, 'queue_limit': 8, 'cache': 25, 'db_capacity': 58, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 358}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0359(self):
        config = {'ticks': 7, 'traffic': 32, 'workers': 3, 'capacity': 5, 'queue_limit': 28, 'cache': 50, 'db_capacity': 6, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 359}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0360(self):
        config = {'ticks': 3, 'traffic': 23, 'workers': 7, 'capacity': 15, 'queue_limit': 59, 'cache': 50, 'db_capacity': 30, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 360}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0361(self):
        config = {'ticks': 14, 'traffic': 53, 'workers': 4, 'capacity': 8, 'queue_limit': 26, 'cache': 0, 'db_capacity': 57, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 361}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0362(self):
        config = {'ticks': 13, 'traffic': 70, 'workers': 1, 'capacity': 14, 'queue_limit': 56, 'cache': 0, 'db_capacity': 18, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 362}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0363(self):
        config = {'ticks': 4, 'traffic': 22, 'workers': 5, 'capacity': 12, 'queue_limit': 14, 'cache': 100, 'db_capacity': 50, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 363}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0364(self):
        config = {'ticks': 12, 'traffic': 14, 'workers': 2, 'capacity': 3, 'queue_limit': 14, 'cache': 0, 'db_capacity': 51, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 364}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0365(self):
        config = {'ticks': 9, 'traffic': 50, 'workers': 6, 'capacity': 13, 'queue_limit': 47, 'cache': 25, 'db_capacity': 54, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 365}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0366(self):
        config = {'ticks': 13, 'traffic': 48, 'workers': 3, 'capacity': 3, 'queue_limit': 8, 'cache': 25, 'db_capacity': 14, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 366}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0367(self):
        config = {'ticks': 1, 'traffic': 10, 'workers': 7, 'capacity': 4, 'queue_limit': 2, 'cache': 100, 'db_capacity': 44, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 367}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0368(self):
        config = {'ticks': 4, 'traffic': 61, 'workers': 5, 'capacity': 12, 'queue_limit': 49, 'cache': 100, 'db_capacity': 52, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 368}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0369(self):
        config = {'ticks': 2, 'traffic': 31, 'workers': 6, 'capacity': 14, 'queue_limit': 58, 'cache': 50, 'db_capacity': 57, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 369}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0370(self):
        config = {'ticks': 15, 'traffic': 22, 'workers': 8, 'capacity': 9, 'queue_limit': 18, 'cache': 100, 'db_capacity': 40, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 370}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0371(self):
        config = {'ticks': 7, 'traffic': 1, 'workers': 3, 'capacity': 13, 'queue_limit': 59, 'cache': 25, 'db_capacity': 60, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 371}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0372(self):
        config = {'ticks': 10, 'traffic': 60, 'workers': 5, 'capacity': 4, 'queue_limit': 20, 'cache': 25, 'db_capacity': 47, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 372}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0373(self):
        config = {'ticks': 3, 'traffic': 57, 'workers': 8, 'capacity': 3, 'queue_limit': 16, 'cache': 50, 'db_capacity': 55, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 373}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0374(self):
        config = {'ticks': 13, 'traffic': 49, 'workers': 6, 'capacity': 1, 'queue_limit': 47, 'cache': 25, 'db_capacity': 37, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 374}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0375(self):
        config = {'ticks': 3, 'traffic': 22, 'workers': 2, 'capacity': 4, 'queue_limit': 27, 'cache': 100, 'db_capacity': 40, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 375}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0376(self):
        config = {'ticks': 14, 'traffic': 24, 'workers': 5, 'capacity': 2, 'queue_limit': 59, 'cache': 50, 'db_capacity': 43, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 376}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0377(self):
        config = {'ticks': 11, 'traffic': 12, 'workers': 4, 'capacity': 11, 'queue_limit': 21, 'cache': 50, 'db_capacity': 25, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 377}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0378(self):
        config = {'ticks': 7, 'traffic': 63, 'workers': 2, 'capacity': 11, 'queue_limit': 55, 'cache': 50, 'db_capacity': 41, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 378}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0379(self):
        config = {'ticks': 5, 'traffic': 27, 'workers': 7, 'capacity': 11, 'queue_limit': 58, 'cache': 100, 'db_capacity': 24, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 379}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0380(self):
        config = {'ticks': 7, 'traffic': 22, 'workers': 2, 'capacity': 15, 'queue_limit': 55, 'cache': 0, 'db_capacity': 25, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 380}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0381(self):
        config = {'ticks': 10, 'traffic': 56, 'workers': 7, 'capacity': 1, 'queue_limit': 15, 'cache': 100, 'db_capacity': 28, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 381}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0382(self):
        config = {'ticks': 2, 'traffic': 22, 'workers': 7, 'capacity': 5, 'queue_limit': 10, 'cache': 0, 'db_capacity': 42, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 382}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0383(self):
        config = {'ticks': 13, 'traffic': 22, 'workers': 2, 'capacity': 11, 'queue_limit': 1, 'cache': 25, 'db_capacity': 60, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 383}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0384(self):
        config = {'ticks': 11, 'traffic': 32, 'workers': 7, 'capacity': 8, 'queue_limit': 36, 'cache': 0, 'db_capacity': 5, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 384}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0385(self):
        config = {'ticks': 7, 'traffic': 3, 'workers': 1, 'capacity': 9, 'queue_limit': 8, 'cache': 25, 'db_capacity': 29, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 385}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0386(self):
        config = {'ticks': 10, 'traffic': 61, 'workers': 8, 'capacity': 5, 'queue_limit': 50, 'cache': 25, 'db_capacity': 60, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 386}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0387(self):
        config = {'ticks': 3, 'traffic': 59, 'workers': 6, 'capacity': 1, 'queue_limit': 38, 'cache': 25, 'db_capacity': 2, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 387}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0388(self):
        config = {'ticks': 13, 'traffic': 19, 'workers': 1, 'capacity': 7, 'queue_limit': 46, 'cache': 0, 'db_capacity': 33, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 388}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0389(self):
        config = {'ticks': 9, 'traffic': 28, 'workers': 1, 'capacity': 14, 'queue_limit': 30, 'cache': 0, 'db_capacity': 38, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 389}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0390(self):
        config = {'ticks': 1, 'traffic': 22, 'workers': 5, 'capacity': 10, 'queue_limit': 55, 'cache': 25, 'db_capacity': 51, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 390}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0391(self):
        config = {'ticks': 4, 'traffic': 10, 'workers': 2, 'capacity': 10, 'queue_limit': 36, 'cache': 25, 'db_capacity': 19, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 391}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0392(self):
        config = {'ticks': 10, 'traffic': 27, 'workers': 8, 'capacity': 11, 'queue_limit': 1, 'cache': 25, 'db_capacity': 9, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 392}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0393(self):
        config = {'ticks': 6, 'traffic': 49, 'workers': 6, 'capacity': 14, 'queue_limit': 29, 'cache': 25, 'db_capacity': 36, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 393}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0394(self):
        config = {'ticks': 1, 'traffic': 14, 'workers': 5, 'capacity': 3, 'queue_limit': 57, 'cache': 0, 'db_capacity': 13, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 394}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0395(self):
        config = {'ticks': 15, 'traffic': 27, 'workers': 7, 'capacity': 15, 'queue_limit': 18, 'cache': 100, 'db_capacity': 16, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 395}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0396(self):
        config = {'ticks': 13, 'traffic': 58, 'workers': 5, 'capacity': 4, 'queue_limit': 23, 'cache': 50, 'db_capacity': 37, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 396}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0397(self):
        config = {'ticks': 11, 'traffic': 19, 'workers': 3, 'capacity': 10, 'queue_limit': 45, 'cache': 50, 'db_capacity': 6, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 397}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0398(self):
        config = {'ticks': 11, 'traffic': 29, 'workers': 5, 'capacity': 12, 'queue_limit': 47, 'cache': 100, 'db_capacity': 54, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 398}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_0399(self):
        config = {'ticks': 3, 'traffic': 70, 'workers': 8, 'capacity': 15, 'queue_limit': 27, 'cache': 25, 'db_capacity': 39, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 399}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

