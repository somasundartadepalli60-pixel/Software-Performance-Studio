import unittest
from engine import simulate

class WorkloadBenchmarks(unittest.TestCase):
    def test_workload_1200(self):
        config = {'ticks': 4, 'traffic': 43, 'workers': 5, 'capacity': 12, 'queue_limit': 44, 'cache': 50, 'db_capacity': 52, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1200}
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

    def test_workload_1201(self):
        config = {'ticks': 9, 'traffic': 5, 'workers': 5, 'capacity': 2, 'queue_limit': 48, 'cache': 100, 'db_capacity': 16, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1201}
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

    def test_workload_1202(self):
        config = {'ticks': 15, 'traffic': 0, 'workers': 2, 'capacity': 8, 'queue_limit': 36, 'cache': 50, 'db_capacity': 21, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1202}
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

    def test_workload_1203(self):
        config = {'ticks': 1, 'traffic': 48, 'workers': 4, 'capacity': 6, 'queue_limit': 60, 'cache': 50, 'db_capacity': 38, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1203}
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

    def test_workload_1204(self):
        config = {'ticks': 8, 'traffic': 30, 'workers': 1, 'capacity': 11, 'queue_limit': 54, 'cache': 0, 'db_capacity': 1, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1204}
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

    def test_workload_1205(self):
        config = {'ticks': 12, 'traffic': 43, 'workers': 2, 'capacity': 6, 'queue_limit': 52, 'cache': 25, 'db_capacity': 16, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1205}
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

    def test_workload_1206(self):
        config = {'ticks': 3, 'traffic': 16, 'workers': 3, 'capacity': 2, 'queue_limit': 33, 'cache': 0, 'db_capacity': 51, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1206}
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

    def test_workload_1207(self):
        config = {'ticks': 14, 'traffic': 18, 'workers': 5, 'capacity': 3, 'queue_limit': 44, 'cache': 25, 'db_capacity': 13, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1207}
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

    def test_workload_1208(self):
        config = {'ticks': 3, 'traffic': 13, 'workers': 5, 'capacity': 13, 'queue_limit': 43, 'cache': 100, 'db_capacity': 4, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1208}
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

    def test_workload_1209(self):
        config = {'ticks': 14, 'traffic': 2, 'workers': 1, 'capacity': 4, 'queue_limit': 46, 'cache': 50, 'db_capacity': 54, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1209}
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

    def test_workload_1210(self):
        config = {'ticks': 11, 'traffic': 55, 'workers': 5, 'capacity': 9, 'queue_limit': 18, 'cache': 100, 'db_capacity': 37, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1210}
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

    def test_workload_1211(self):
        config = {'ticks': 15, 'traffic': 45, 'workers': 3, 'capacity': 15, 'queue_limit': 50, 'cache': 25, 'db_capacity': 32, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1211}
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

    def test_workload_1212(self):
        config = {'ticks': 13, 'traffic': 65, 'workers': 4, 'capacity': 11, 'queue_limit': 4, 'cache': 100, 'db_capacity': 55, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1212}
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

    def test_workload_1213(self):
        config = {'ticks': 1, 'traffic': 61, 'workers': 6, 'capacity': 2, 'queue_limit': 33, 'cache': 100, 'db_capacity': 8, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1213}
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

    def test_workload_1214(self):
        config = {'ticks': 12, 'traffic': 32, 'workers': 8, 'capacity': 3, 'queue_limit': 59, 'cache': 25, 'db_capacity': 12, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1214}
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

    def test_workload_1215(self):
        config = {'ticks': 2, 'traffic': 19, 'workers': 8, 'capacity': 2, 'queue_limit': 14, 'cache': 25, 'db_capacity': 34, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1215}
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

    def test_workload_1216(self):
        config = {'ticks': 14, 'traffic': 52, 'workers': 3, 'capacity': 7, 'queue_limit': 21, 'cache': 25, 'db_capacity': 9, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1216}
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

    def test_workload_1217(self):
        config = {'ticks': 8, 'traffic': 61, 'workers': 4, 'capacity': 10, 'queue_limit': 19, 'cache': 100, 'db_capacity': 37, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1217}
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

    def test_workload_1218(self):
        config = {'ticks': 1, 'traffic': 18, 'workers': 6, 'capacity': 15, 'queue_limit': 59, 'cache': 100, 'db_capacity': 56, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1218}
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

    def test_workload_1219(self):
        config = {'ticks': 4, 'traffic': 62, 'workers': 4, 'capacity': 2, 'queue_limit': 21, 'cache': 25, 'db_capacity': 51, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1219}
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

    def test_workload_1220(self):
        config = {'ticks': 10, 'traffic': 62, 'workers': 3, 'capacity': 1, 'queue_limit': 37, 'cache': 100, 'db_capacity': 32, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1220}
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

    def test_workload_1221(self):
        config = {'ticks': 7, 'traffic': 64, 'workers': 2, 'capacity': 9, 'queue_limit': 49, 'cache': 0, 'db_capacity': 55, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1221}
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

    def test_workload_1222(self):
        config = {'ticks': 6, 'traffic': 70, 'workers': 6, 'capacity': 7, 'queue_limit': 6, 'cache': 0, 'db_capacity': 15, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1222}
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

    def test_workload_1223(self):
        config = {'ticks': 13, 'traffic': 57, 'workers': 3, 'capacity': 6, 'queue_limit': 60, 'cache': 50, 'db_capacity': 31, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1223}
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

    def test_workload_1224(self):
        config = {'ticks': 9, 'traffic': 7, 'workers': 4, 'capacity': 12, 'queue_limit': 46, 'cache': 100, 'db_capacity': 43, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1224}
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

    def test_workload_1225(self):
        config = {'ticks': 7, 'traffic': 12, 'workers': 5, 'capacity': 15, 'queue_limit': 4, 'cache': 25, 'db_capacity': 58, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1225}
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

    def test_workload_1226(self):
        config = {'ticks': 11, 'traffic': 23, 'workers': 8, 'capacity': 10, 'queue_limit': 39, 'cache': 100, 'db_capacity': 44, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1226}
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

    def test_workload_1227(self):
        config = {'ticks': 14, 'traffic': 30, 'workers': 3, 'capacity': 11, 'queue_limit': 49, 'cache': 50, 'db_capacity': 26, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1227}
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

    def test_workload_1228(self):
        config = {'ticks': 7, 'traffic': 9, 'workers': 3, 'capacity': 2, 'queue_limit': 53, 'cache': 100, 'db_capacity': 17, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1228}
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

    def test_workload_1229(self):
        config = {'ticks': 6, 'traffic': 51, 'workers': 7, 'capacity': 3, 'queue_limit': 12, 'cache': 50, 'db_capacity': 10, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1229}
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

    def test_workload_1230(self):
        config = {'ticks': 7, 'traffic': 43, 'workers': 6, 'capacity': 11, 'queue_limit': 51, 'cache': 50, 'db_capacity': 15, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1230}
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

    def test_workload_1231(self):
        config = {'ticks': 11, 'traffic': 57, 'workers': 4, 'capacity': 9, 'queue_limit': 53, 'cache': 25, 'db_capacity': 58, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1231}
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

    def test_workload_1232(self):
        config = {'ticks': 8, 'traffic': 62, 'workers': 3, 'capacity': 8, 'queue_limit': 0, 'cache': 50, 'db_capacity': 50, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1232}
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

    def test_workload_1233(self):
        config = {'ticks': 1, 'traffic': 0, 'workers': 1, 'capacity': 13, 'queue_limit': 1, 'cache': 100, 'db_capacity': 14, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1233}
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

    def test_workload_1234(self):
        config = {'ticks': 3, 'traffic': 55, 'workers': 7, 'capacity': 2, 'queue_limit': 15, 'cache': 50, 'db_capacity': 1, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1234}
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

    def test_workload_1235(self):
        config = {'ticks': 10, 'traffic': 68, 'workers': 8, 'capacity': 8, 'queue_limit': 16, 'cache': 50, 'db_capacity': 3, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1235}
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

    def test_workload_1236(self):
        config = {'ticks': 4, 'traffic': 4, 'workers': 8, 'capacity': 3, 'queue_limit': 60, 'cache': 100, 'db_capacity': 5, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1236}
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

    def test_workload_1237(self):
        config = {'ticks': 2, 'traffic': 62, 'workers': 4, 'capacity': 12, 'queue_limit': 37, 'cache': 25, 'db_capacity': 10, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1237}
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

    def test_workload_1238(self):
        config = {'ticks': 4, 'traffic': 49, 'workers': 6, 'capacity': 5, 'queue_limit': 48, 'cache': 50, 'db_capacity': 17, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1238}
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

    def test_workload_1239(self):
        config = {'ticks': 13, 'traffic': 15, 'workers': 7, 'capacity': 12, 'queue_limit': 8, 'cache': 50, 'db_capacity': 49, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1239}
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

    def test_workload_1240(self):
        config = {'ticks': 8, 'traffic': 52, 'workers': 8, 'capacity': 8, 'queue_limit': 13, 'cache': 25, 'db_capacity': 53, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1240}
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

    def test_workload_1241(self):
        config = {'ticks': 14, 'traffic': 35, 'workers': 6, 'capacity': 14, 'queue_limit': 24, 'cache': 50, 'db_capacity': 34, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1241}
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

    def test_workload_1242(self):
        config = {'ticks': 6, 'traffic': 27, 'workers': 2, 'capacity': 4, 'queue_limit': 51, 'cache': 50, 'db_capacity': 15, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1242}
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

    def test_workload_1243(self):
        config = {'ticks': 15, 'traffic': 70, 'workers': 8, 'capacity': 12, 'queue_limit': 8, 'cache': 0, 'db_capacity': 2, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1243}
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

    def test_workload_1244(self):
        config = {'ticks': 11, 'traffic': 6, 'workers': 2, 'capacity': 4, 'queue_limit': 19, 'cache': 0, 'db_capacity': 39, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1244}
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

    def test_workload_1245(self):
        config = {'ticks': 12, 'traffic': 40, 'workers': 8, 'capacity': 10, 'queue_limit': 52, 'cache': 50, 'db_capacity': 58, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1245}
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

    def test_workload_1246(self):
        config = {'ticks': 10, 'traffic': 28, 'workers': 6, 'capacity': 2, 'queue_limit': 7, 'cache': 50, 'db_capacity': 45, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1246}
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

    def test_workload_1247(self):
        config = {'ticks': 12, 'traffic': 61, 'workers': 3, 'capacity': 2, 'queue_limit': 10, 'cache': 25, 'db_capacity': 47, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1247}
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

    def test_workload_1248(self):
        config = {'ticks': 10, 'traffic': 1, 'workers': 4, 'capacity': 3, 'queue_limit': 23, 'cache': 0, 'db_capacity': 32, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1248}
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

    def test_workload_1249(self):
        config = {'ticks': 2, 'traffic': 57, 'workers': 5, 'capacity': 4, 'queue_limit': 35, 'cache': 100, 'db_capacity': 41, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1249}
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

    def test_workload_1250(self):
        config = {'ticks': 12, 'traffic': 60, 'workers': 2, 'capacity': 4, 'queue_limit': 48, 'cache': 50, 'db_capacity': 39, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1250}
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

    def test_workload_1251(self):
        config = {'ticks': 10, 'traffic': 58, 'workers': 6, 'capacity': 4, 'queue_limit': 34, 'cache': 50, 'db_capacity': 51, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1251}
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

    def test_workload_1252(self):
        config = {'ticks': 4, 'traffic': 27, 'workers': 1, 'capacity': 9, 'queue_limit': 57, 'cache': 0, 'db_capacity': 58, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1252}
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

    def test_workload_1253(self):
        config = {'ticks': 15, 'traffic': 43, 'workers': 3, 'capacity': 8, 'queue_limit': 50, 'cache': 50, 'db_capacity': 48, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1253}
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

    def test_workload_1254(self):
        config = {'ticks': 5, 'traffic': 6, 'workers': 2, 'capacity': 14, 'queue_limit': 52, 'cache': 50, 'db_capacity': 60, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1254}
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

    def test_workload_1255(self):
        config = {'ticks': 13, 'traffic': 17, 'workers': 8, 'capacity': 13, 'queue_limit': 49, 'cache': 100, 'db_capacity': 48, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1255}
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

    def test_workload_1256(self):
        config = {'ticks': 13, 'traffic': 34, 'workers': 7, 'capacity': 3, 'queue_limit': 9, 'cache': 0, 'db_capacity': 47, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1256}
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

    def test_workload_1257(self):
        config = {'ticks': 10, 'traffic': 41, 'workers': 2, 'capacity': 13, 'queue_limit': 58, 'cache': 50, 'db_capacity': 15, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1257}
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

    def test_workload_1258(self):
        config = {'ticks': 7, 'traffic': 60, 'workers': 2, 'capacity': 2, 'queue_limit': 8, 'cache': 50, 'db_capacity': 6, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1258}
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

    def test_workload_1259(self):
        config = {'ticks': 11, 'traffic': 69, 'workers': 4, 'capacity': 13, 'queue_limit': 16, 'cache': 25, 'db_capacity': 37, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1259}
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

    def test_workload_1260(self):
        config = {'ticks': 8, 'traffic': 22, 'workers': 6, 'capacity': 1, 'queue_limit': 42, 'cache': 50, 'db_capacity': 26, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1260}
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

    def test_workload_1261(self):
        config = {'ticks': 10, 'traffic': 70, 'workers': 2, 'capacity': 11, 'queue_limit': 12, 'cache': 0, 'db_capacity': 38, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1261}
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

    def test_workload_1262(self):
        config = {'ticks': 2, 'traffic': 29, 'workers': 7, 'capacity': 10, 'queue_limit': 59, 'cache': 100, 'db_capacity': 42, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1262}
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

    def test_workload_1263(self):
        config = {'ticks': 7, 'traffic': 63, 'workers': 2, 'capacity': 10, 'queue_limit': 23, 'cache': 0, 'db_capacity': 15, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1263}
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

    def test_workload_1264(self):
        config = {'ticks': 15, 'traffic': 24, 'workers': 6, 'capacity': 6, 'queue_limit': 48, 'cache': 25, 'db_capacity': 57, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1264}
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

    def test_workload_1265(self):
        config = {'ticks': 12, 'traffic': 56, 'workers': 1, 'capacity': 13, 'queue_limit': 0, 'cache': 50, 'db_capacity': 3, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1265}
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

    def test_workload_1266(self):
        config = {'ticks': 10, 'traffic': 19, 'workers': 7, 'capacity': 12, 'queue_limit': 25, 'cache': 50, 'db_capacity': 16, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1266}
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

    def test_workload_1267(self):
        config = {'ticks': 15, 'traffic': 46, 'workers': 7, 'capacity': 9, 'queue_limit': 43, 'cache': 100, 'db_capacity': 16, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1267}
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

    def test_workload_1268(self):
        config = {'ticks': 1, 'traffic': 13, 'workers': 5, 'capacity': 9, 'queue_limit': 7, 'cache': 100, 'db_capacity': 38, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1268}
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

    def test_workload_1269(self):
        config = {'ticks': 2, 'traffic': 17, 'workers': 6, 'capacity': 14, 'queue_limit': 59, 'cache': 100, 'db_capacity': 1, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1269}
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

    def test_workload_1270(self):
        config = {'ticks': 7, 'traffic': 63, 'workers': 5, 'capacity': 1, 'queue_limit': 42, 'cache': 25, 'db_capacity': 45, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1270}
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

    def test_workload_1271(self):
        config = {'ticks': 14, 'traffic': 64, 'workers': 8, 'capacity': 7, 'queue_limit': 17, 'cache': 50, 'db_capacity': 47, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1271}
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

    def test_workload_1272(self):
        config = {'ticks': 8, 'traffic': 20, 'workers': 1, 'capacity': 11, 'queue_limit': 52, 'cache': 0, 'db_capacity': 59, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1272}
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

    def test_workload_1273(self):
        config = {'ticks': 11, 'traffic': 10, 'workers': 2, 'capacity': 5, 'queue_limit': 47, 'cache': 100, 'db_capacity': 10, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1273}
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

    def test_workload_1274(self):
        config = {'ticks': 8, 'traffic': 26, 'workers': 8, 'capacity': 6, 'queue_limit': 18, 'cache': 0, 'db_capacity': 14, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1274}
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

    def test_workload_1275(self):
        config = {'ticks': 2, 'traffic': 69, 'workers': 3, 'capacity': 13, 'queue_limit': 25, 'cache': 100, 'db_capacity': 32, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1275}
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

    def test_workload_1276(self):
        config = {'ticks': 13, 'traffic': 66, 'workers': 7, 'capacity': 12, 'queue_limit': 55, 'cache': 0, 'db_capacity': 27, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1276}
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

    def test_workload_1277(self):
        config = {'ticks': 3, 'traffic': 2, 'workers': 7, 'capacity': 13, 'queue_limit': 28, 'cache': 25, 'db_capacity': 15, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1277}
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

    def test_workload_1278(self):
        config = {'ticks': 3, 'traffic': 33, 'workers': 7, 'capacity': 8, 'queue_limit': 20, 'cache': 0, 'db_capacity': 15, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1278}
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

    def test_workload_1279(self):
        config = {'ticks': 1, 'traffic': 40, 'workers': 4, 'capacity': 10, 'queue_limit': 40, 'cache': 50, 'db_capacity': 13, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1279}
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

    def test_workload_1280(self):
        config = {'ticks': 3, 'traffic': 7, 'workers': 8, 'capacity': 6, 'queue_limit': 35, 'cache': 25, 'db_capacity': 28, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1280}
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

    def test_workload_1281(self):
        config = {'ticks': 8, 'traffic': 51, 'workers': 4, 'capacity': 4, 'queue_limit': 3, 'cache': 50, 'db_capacity': 44, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1281}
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

    def test_workload_1282(self):
        config = {'ticks': 13, 'traffic': 65, 'workers': 8, 'capacity': 6, 'queue_limit': 24, 'cache': 100, 'db_capacity': 48, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1282}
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

    def test_workload_1283(self):
        config = {'ticks': 7, 'traffic': 65, 'workers': 3, 'capacity': 2, 'queue_limit': 4, 'cache': 25, 'db_capacity': 34, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1283}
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

    def test_workload_1284(self):
        config = {'ticks': 15, 'traffic': 38, 'workers': 6, 'capacity': 4, 'queue_limit': 1, 'cache': 100, 'db_capacity': 54, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1284}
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

    def test_workload_1285(self):
        config = {'ticks': 2, 'traffic': 23, 'workers': 8, 'capacity': 14, 'queue_limit': 2, 'cache': 0, 'db_capacity': 2, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1285}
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

    def test_workload_1286(self):
        config = {'ticks': 8, 'traffic': 14, 'workers': 8, 'capacity': 9, 'queue_limit': 37, 'cache': 100, 'db_capacity': 28, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1286}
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

    def test_workload_1287(self):
        config = {'ticks': 1, 'traffic': 53, 'workers': 2, 'capacity': 7, 'queue_limit': 1, 'cache': 0, 'db_capacity': 17, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1287}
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

    def test_workload_1288(self):
        config = {'ticks': 4, 'traffic': 69, 'workers': 3, 'capacity': 5, 'queue_limit': 40, 'cache': 50, 'db_capacity': 15, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1288}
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

    def test_workload_1289(self):
        config = {'ticks': 12, 'traffic': 19, 'workers': 5, 'capacity': 9, 'queue_limit': 31, 'cache': 0, 'db_capacity': 3, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1289}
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

    def test_workload_1290(self):
        config = {'ticks': 11, 'traffic': 67, 'workers': 6, 'capacity': 11, 'queue_limit': 14, 'cache': 25, 'db_capacity': 18, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1290}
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

    def test_workload_1291(self):
        config = {'ticks': 12, 'traffic': 45, 'workers': 7, 'capacity': 9, 'queue_limit': 54, 'cache': 25, 'db_capacity': 53, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1291}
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

    def test_workload_1292(self):
        config = {'ticks': 15, 'traffic': 51, 'workers': 5, 'capacity': 10, 'queue_limit': 11, 'cache': 0, 'db_capacity': 40, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1292}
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

    def test_workload_1293(self):
        config = {'ticks': 15, 'traffic': 43, 'workers': 2, 'capacity': 14, 'queue_limit': 36, 'cache': 50, 'db_capacity': 47, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1293}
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

    def test_workload_1294(self):
        config = {'ticks': 12, 'traffic': 30, 'workers': 1, 'capacity': 4, 'queue_limit': 27, 'cache': 100, 'db_capacity': 36, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1294}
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

    def test_workload_1295(self):
        config = {'ticks': 3, 'traffic': 61, 'workers': 2, 'capacity': 5, 'queue_limit': 32, 'cache': 25, 'db_capacity': 55, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1295}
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

    def test_workload_1296(self):
        config = {'ticks': 8, 'traffic': 15, 'workers': 3, 'capacity': 9, 'queue_limit': 32, 'cache': 25, 'db_capacity': 24, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1296}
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

    def test_workload_1297(self):
        config = {'ticks': 14, 'traffic': 20, 'workers': 1, 'capacity': 12, 'queue_limit': 17, 'cache': 0, 'db_capacity': 31, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1297}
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

    def test_workload_1298(self):
        config = {'ticks': 4, 'traffic': 59, 'workers': 5, 'capacity': 5, 'queue_limit': 35, 'cache': 25, 'db_capacity': 42, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1298}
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

    def test_workload_1299(self):
        config = {'ticks': 9, 'traffic': 20, 'workers': 3, 'capacity': 3, 'queue_limit': 2, 'cache': 0, 'db_capacity': 47, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1299}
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

    def test_workload_1300(self):
        config = {'ticks': 12, 'traffic': 62, 'workers': 1, 'capacity': 2, 'queue_limit': 50, 'cache': 50, 'db_capacity': 29, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1300}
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

    def test_workload_1301(self):
        config = {'ticks': 7, 'traffic': 49, 'workers': 6, 'capacity': 4, 'queue_limit': 46, 'cache': 50, 'db_capacity': 22, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1301}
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

    def test_workload_1302(self):
        config = {'ticks': 3, 'traffic': 2, 'workers': 2, 'capacity': 11, 'queue_limit': 11, 'cache': 50, 'db_capacity': 35, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1302}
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

    def test_workload_1303(self):
        config = {'ticks': 7, 'traffic': 5, 'workers': 7, 'capacity': 8, 'queue_limit': 50, 'cache': 25, 'db_capacity': 19, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1303}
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

    def test_workload_1304(self):
        config = {'ticks': 3, 'traffic': 67, 'workers': 3, 'capacity': 4, 'queue_limit': 50, 'cache': 0, 'db_capacity': 35, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1304}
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

    def test_workload_1305(self):
        config = {'ticks': 6, 'traffic': 23, 'workers': 8, 'capacity': 13, 'queue_limit': 9, 'cache': 50, 'db_capacity': 20, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1305}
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

    def test_workload_1306(self):
        config = {'ticks': 2, 'traffic': 47, 'workers': 7, 'capacity': 9, 'queue_limit': 27, 'cache': 0, 'db_capacity': 49, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1306}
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

    def test_workload_1307(self):
        config = {'ticks': 2, 'traffic': 51, 'workers': 3, 'capacity': 14, 'queue_limit': 28, 'cache': 25, 'db_capacity': 8, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1307}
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

    def test_workload_1308(self):
        config = {'ticks': 9, 'traffic': 22, 'workers': 2, 'capacity': 4, 'queue_limit': 40, 'cache': 100, 'db_capacity': 2, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1308}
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

    def test_workload_1309(self):
        config = {'ticks': 9, 'traffic': 24, 'workers': 4, 'capacity': 5, 'queue_limit': 27, 'cache': 100, 'db_capacity': 18, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1309}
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

    def test_workload_1310(self):
        config = {'ticks': 9, 'traffic': 48, 'workers': 7, 'capacity': 1, 'queue_limit': 31, 'cache': 100, 'db_capacity': 11, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1310}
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

    def test_workload_1311(self):
        config = {'ticks': 2, 'traffic': 70, 'workers': 3, 'capacity': 4, 'queue_limit': 2, 'cache': 0, 'db_capacity': 3, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1311}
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

    def test_workload_1312(self):
        config = {'ticks': 7, 'traffic': 40, 'workers': 2, 'capacity': 8, 'queue_limit': 58, 'cache': 100, 'db_capacity': 47, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1312}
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

    def test_workload_1313(self):
        config = {'ticks': 5, 'traffic': 27, 'workers': 1, 'capacity': 1, 'queue_limit': 30, 'cache': 50, 'db_capacity': 59, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1313}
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

    def test_workload_1314(self):
        config = {'ticks': 1, 'traffic': 6, 'workers': 1, 'capacity': 7, 'queue_limit': 18, 'cache': 100, 'db_capacity': 10, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1314}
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

    def test_workload_1315(self):
        config = {'ticks': 14, 'traffic': 19, 'workers': 1, 'capacity': 4, 'queue_limit': 26, 'cache': 100, 'db_capacity': 15, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1315}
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

    def test_workload_1316(self):
        config = {'ticks': 11, 'traffic': 61, 'workers': 4, 'capacity': 12, 'queue_limit': 7, 'cache': 0, 'db_capacity': 45, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1316}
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

    def test_workload_1317(self):
        config = {'ticks': 7, 'traffic': 22, 'workers': 3, 'capacity': 5, 'queue_limit': 20, 'cache': 25, 'db_capacity': 20, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1317}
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

    def test_workload_1318(self):
        config = {'ticks': 8, 'traffic': 23, 'workers': 8, 'capacity': 15, 'queue_limit': 7, 'cache': 0, 'db_capacity': 7, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1318}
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

    def test_workload_1319(self):
        config = {'ticks': 9, 'traffic': 55, 'workers': 1, 'capacity': 10, 'queue_limit': 36, 'cache': 50, 'db_capacity': 9, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1319}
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

    def test_workload_1320(self):
        config = {'ticks': 15, 'traffic': 46, 'workers': 3, 'capacity': 8, 'queue_limit': 6, 'cache': 0, 'db_capacity': 2, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1320}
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

    def test_workload_1321(self):
        config = {'ticks': 5, 'traffic': 47, 'workers': 4, 'capacity': 13, 'queue_limit': 49, 'cache': 50, 'db_capacity': 46, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1321}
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

    def test_workload_1322(self):
        config = {'ticks': 6, 'traffic': 54, 'workers': 5, 'capacity': 7, 'queue_limit': 26, 'cache': 25, 'db_capacity': 59, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1322}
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

    def test_workload_1323(self):
        config = {'ticks': 6, 'traffic': 35, 'workers': 8, 'capacity': 9, 'queue_limit': 48, 'cache': 0, 'db_capacity': 48, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1323}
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

    def test_workload_1324(self):
        config = {'ticks': 12, 'traffic': 68, 'workers': 3, 'capacity': 3, 'queue_limit': 2, 'cache': 100, 'db_capacity': 50, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1324}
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

    def test_workload_1325(self):
        config = {'ticks': 11, 'traffic': 52, 'workers': 4, 'capacity': 15, 'queue_limit': 49, 'cache': 0, 'db_capacity': 51, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1325}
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

    def test_workload_1326(self):
        config = {'ticks': 11, 'traffic': 0, 'workers': 8, 'capacity': 1, 'queue_limit': 17, 'cache': 25, 'db_capacity': 54, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1326}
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

    def test_workload_1327(self):
        config = {'ticks': 6, 'traffic': 43, 'workers': 5, 'capacity': 4, 'queue_limit': 20, 'cache': 50, 'db_capacity': 16, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1327}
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

    def test_workload_1328(self):
        config = {'ticks': 15, 'traffic': 30, 'workers': 3, 'capacity': 1, 'queue_limit': 32, 'cache': 25, 'db_capacity': 56, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1328}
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

    def test_workload_1329(self):
        config = {'ticks': 7, 'traffic': 70, 'workers': 1, 'capacity': 1, 'queue_limit': 56, 'cache': 100, 'db_capacity': 54, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1329}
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

    def test_workload_1330(self):
        config = {'ticks': 1, 'traffic': 26, 'workers': 4, 'capacity': 14, 'queue_limit': 41, 'cache': 50, 'db_capacity': 22, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1330}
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

    def test_workload_1331(self):
        config = {'ticks': 7, 'traffic': 57, 'workers': 7, 'capacity': 10, 'queue_limit': 10, 'cache': 100, 'db_capacity': 28, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1331}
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

    def test_workload_1332(self):
        config = {'ticks': 6, 'traffic': 41, 'workers': 1, 'capacity': 12, 'queue_limit': 56, 'cache': 50, 'db_capacity': 20, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1332}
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

    def test_workload_1333(self):
        config = {'ticks': 9, 'traffic': 59, 'workers': 1, 'capacity': 7, 'queue_limit': 37, 'cache': 50, 'db_capacity': 27, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1333}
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

    def test_workload_1334(self):
        config = {'ticks': 4, 'traffic': 15, 'workers': 3, 'capacity': 14, 'queue_limit': 14, 'cache': 25, 'db_capacity': 4, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1334}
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

    def test_workload_1335(self):
        config = {'ticks': 5, 'traffic': 63, 'workers': 6, 'capacity': 7, 'queue_limit': 16, 'cache': 100, 'db_capacity': 9, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1335}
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

    def test_workload_1336(self):
        config = {'ticks': 10, 'traffic': 17, 'workers': 5, 'capacity': 15, 'queue_limit': 42, 'cache': 25, 'db_capacity': 48, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1336}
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

    def test_workload_1337(self):
        config = {'ticks': 4, 'traffic': 17, 'workers': 4, 'capacity': 15, 'queue_limit': 40, 'cache': 100, 'db_capacity': 51, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1337}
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

    def test_workload_1338(self):
        config = {'ticks': 11, 'traffic': 55, 'workers': 6, 'capacity': 1, 'queue_limit': 24, 'cache': 25, 'db_capacity': 46, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1338}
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

    def test_workload_1339(self):
        config = {'ticks': 13, 'traffic': 38, 'workers': 2, 'capacity': 5, 'queue_limit': 10, 'cache': 0, 'db_capacity': 36, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1339}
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

    def test_workload_1340(self):
        config = {'ticks': 5, 'traffic': 62, 'workers': 7, 'capacity': 10, 'queue_limit': 36, 'cache': 50, 'db_capacity': 43, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1340}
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

    def test_workload_1341(self):
        config = {'ticks': 5, 'traffic': 1, 'workers': 1, 'capacity': 11, 'queue_limit': 49, 'cache': 50, 'db_capacity': 43, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1341}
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

    def test_workload_1342(self):
        config = {'ticks': 14, 'traffic': 48, 'workers': 8, 'capacity': 4, 'queue_limit': 11, 'cache': 25, 'db_capacity': 48, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1342}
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

    def test_workload_1343(self):
        config = {'ticks': 2, 'traffic': 3, 'workers': 5, 'capacity': 3, 'queue_limit': 38, 'cache': 25, 'db_capacity': 12, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1343}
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

    def test_workload_1344(self):
        config = {'ticks': 15, 'traffic': 30, 'workers': 6, 'capacity': 5, 'queue_limit': 35, 'cache': 0, 'db_capacity': 48, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1344}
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

    def test_workload_1345(self):
        config = {'ticks': 2, 'traffic': 13, 'workers': 3, 'capacity': 8, 'queue_limit': 51, 'cache': 0, 'db_capacity': 29, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1345}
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

    def test_workload_1346(self):
        config = {'ticks': 3, 'traffic': 19, 'workers': 3, 'capacity': 4, 'queue_limit': 0, 'cache': 50, 'db_capacity': 29, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1346}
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

    def test_workload_1347(self):
        config = {'ticks': 15, 'traffic': 6, 'workers': 7, 'capacity': 13, 'queue_limit': 58, 'cache': 100, 'db_capacity': 46, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1347}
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

    def test_workload_1348(self):
        config = {'ticks': 10, 'traffic': 64, 'workers': 7, 'capacity': 8, 'queue_limit': 51, 'cache': 50, 'db_capacity': 18, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1348}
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

    def test_workload_1349(self):
        config = {'ticks': 2, 'traffic': 57, 'workers': 4, 'capacity': 4, 'queue_limit': 23, 'cache': 25, 'db_capacity': 48, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1349}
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

    def test_workload_1350(self):
        config = {'ticks': 11, 'traffic': 62, 'workers': 1, 'capacity': 3, 'queue_limit': 9, 'cache': 25, 'db_capacity': 32, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1350}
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

    def test_workload_1351(self):
        config = {'ticks': 4, 'traffic': 23, 'workers': 6, 'capacity': 5, 'queue_limit': 9, 'cache': 0, 'db_capacity': 43, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1351}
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

    def test_workload_1352(self):
        config = {'ticks': 15, 'traffic': 36, 'workers': 4, 'capacity': 13, 'queue_limit': 52, 'cache': 25, 'db_capacity': 3, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1352}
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

    def test_workload_1353(self):
        config = {'ticks': 13, 'traffic': 6, 'workers': 4, 'capacity': 11, 'queue_limit': 12, 'cache': 0, 'db_capacity': 9, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1353}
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

    def test_workload_1354(self):
        config = {'ticks': 1, 'traffic': 38, 'workers': 4, 'capacity': 2, 'queue_limit': 18, 'cache': 25, 'db_capacity': 38, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1354}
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

    def test_workload_1355(self):
        config = {'ticks': 8, 'traffic': 28, 'workers': 8, 'capacity': 2, 'queue_limit': 39, 'cache': 25, 'db_capacity': 29, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1355}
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

    def test_workload_1356(self):
        config = {'ticks': 5, 'traffic': 53, 'workers': 8, 'capacity': 6, 'queue_limit': 18, 'cache': 50, 'db_capacity': 21, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1356}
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

    def test_workload_1357(self):
        config = {'ticks': 15, 'traffic': 2, 'workers': 4, 'capacity': 6, 'queue_limit': 18, 'cache': 25, 'db_capacity': 44, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1357}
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

    def test_workload_1358(self):
        config = {'ticks': 2, 'traffic': 25, 'workers': 2, 'capacity': 11, 'queue_limit': 9, 'cache': 0, 'db_capacity': 9, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1358}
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

    def test_workload_1359(self):
        config = {'ticks': 5, 'traffic': 64, 'workers': 1, 'capacity': 1, 'queue_limit': 35, 'cache': 0, 'db_capacity': 21, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1359}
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

    def test_workload_1360(self):
        config = {'ticks': 14, 'traffic': 0, 'workers': 5, 'capacity': 7, 'queue_limit': 44, 'cache': 100, 'db_capacity': 30, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1360}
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

    def test_workload_1361(self):
        config = {'ticks': 6, 'traffic': 40, 'workers': 2, 'capacity': 7, 'queue_limit': 35, 'cache': 0, 'db_capacity': 55, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1361}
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

    def test_workload_1362(self):
        config = {'ticks': 15, 'traffic': 39, 'workers': 1, 'capacity': 9, 'queue_limit': 25, 'cache': 0, 'db_capacity': 15, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1362}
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

    def test_workload_1363(self):
        config = {'ticks': 4, 'traffic': 52, 'workers': 5, 'capacity': 14, 'queue_limit': 26, 'cache': 100, 'db_capacity': 22, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1363}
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

    def test_workload_1364(self):
        config = {'ticks': 15, 'traffic': 56, 'workers': 5, 'capacity': 1, 'queue_limit': 22, 'cache': 25, 'db_capacity': 11, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1364}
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

    def test_workload_1365(self):
        config = {'ticks': 1, 'traffic': 65, 'workers': 1, 'capacity': 10, 'queue_limit': 18, 'cache': 100, 'db_capacity': 44, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1365}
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

    def test_workload_1366(self):
        config = {'ticks': 12, 'traffic': 45, 'workers': 2, 'capacity': 15, 'queue_limit': 55, 'cache': 0, 'db_capacity': 38, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1366}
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

    def test_workload_1367(self):
        config = {'ticks': 7, 'traffic': 16, 'workers': 7, 'capacity': 15, 'queue_limit': 43, 'cache': 100, 'db_capacity': 50, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1367}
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

    def test_workload_1368(self):
        config = {'ticks': 10, 'traffic': 66, 'workers': 1, 'capacity': 9, 'queue_limit': 7, 'cache': 25, 'db_capacity': 20, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1368}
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

    def test_workload_1369(self):
        config = {'ticks': 7, 'traffic': 32, 'workers': 7, 'capacity': 6, 'queue_limit': 48, 'cache': 50, 'db_capacity': 35, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1369}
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

    def test_workload_1370(self):
        config = {'ticks': 11, 'traffic': 27, 'workers': 3, 'capacity': 11, 'queue_limit': 26, 'cache': 0, 'db_capacity': 58, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1370}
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

    def test_workload_1371(self):
        config = {'ticks': 6, 'traffic': 26, 'workers': 7, 'capacity': 13, 'queue_limit': 28, 'cache': 100, 'db_capacity': 25, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1371}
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

    def test_workload_1372(self):
        config = {'ticks': 7, 'traffic': 69, 'workers': 5, 'capacity': 1, 'queue_limit': 5, 'cache': 0, 'db_capacity': 50, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1372}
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

    def test_workload_1373(self):
        config = {'ticks': 3, 'traffic': 36, 'workers': 3, 'capacity': 4, 'queue_limit': 43, 'cache': 50, 'db_capacity': 50, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1373}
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

    def test_workload_1374(self):
        config = {'ticks': 8, 'traffic': 13, 'workers': 1, 'capacity': 12, 'queue_limit': 8, 'cache': 50, 'db_capacity': 26, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1374}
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

    def test_workload_1375(self):
        config = {'ticks': 5, 'traffic': 50, 'workers': 7, 'capacity': 15, 'queue_limit': 8, 'cache': 25, 'db_capacity': 42, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1375}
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

    def test_workload_1376(self):
        config = {'ticks': 11, 'traffic': 35, 'workers': 3, 'capacity': 12, 'queue_limit': 5, 'cache': 25, 'db_capacity': 30, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1376}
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

    def test_workload_1377(self):
        config = {'ticks': 11, 'traffic': 5, 'workers': 1, 'capacity': 15, 'queue_limit': 39, 'cache': 0, 'db_capacity': 26, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1377}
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

    def test_workload_1378(self):
        config = {'ticks': 13, 'traffic': 8, 'workers': 5, 'capacity': 2, 'queue_limit': 37, 'cache': 100, 'db_capacity': 40, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1378}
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

    def test_workload_1379(self):
        config = {'ticks': 5, 'traffic': 14, 'workers': 5, 'capacity': 12, 'queue_limit': 48, 'cache': 25, 'db_capacity': 18, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1379}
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

    def test_workload_1380(self):
        config = {'ticks': 3, 'traffic': 23, 'workers': 5, 'capacity': 3, 'queue_limit': 14, 'cache': 25, 'db_capacity': 20, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1380}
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

    def test_workload_1381(self):
        config = {'ticks': 14, 'traffic': 63, 'workers': 6, 'capacity': 11, 'queue_limit': 31, 'cache': 0, 'db_capacity': 34, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1381}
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

    def test_workload_1382(self):
        config = {'ticks': 1, 'traffic': 33, 'workers': 6, 'capacity': 11, 'queue_limit': 46, 'cache': 25, 'db_capacity': 24, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1382}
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

    def test_workload_1383(self):
        config = {'ticks': 12, 'traffic': 66, 'workers': 2, 'capacity': 1, 'queue_limit': 27, 'cache': 25, 'db_capacity': 46, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1383}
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

    def test_workload_1384(self):
        config = {'ticks': 9, 'traffic': 9, 'workers': 5, 'capacity': 3, 'queue_limit': 2, 'cache': 100, 'db_capacity': 58, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1384}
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

    def test_workload_1385(self):
        config = {'ticks': 4, 'traffic': 6, 'workers': 8, 'capacity': 12, 'queue_limit': 21, 'cache': 50, 'db_capacity': 17, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1385}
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

    def test_workload_1386(self):
        config = {'ticks': 15, 'traffic': 65, 'workers': 3, 'capacity': 7, 'queue_limit': 51, 'cache': 50, 'db_capacity': 6, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1386}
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

    def test_workload_1387(self):
        config = {'ticks': 11, 'traffic': 35, 'workers': 2, 'capacity': 14, 'queue_limit': 23, 'cache': 25, 'db_capacity': 16, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1387}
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

    def test_workload_1388(self):
        config = {'ticks': 8, 'traffic': 55, 'workers': 5, 'capacity': 2, 'queue_limit': 1, 'cache': 0, 'db_capacity': 2, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1388}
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

    def test_workload_1389(self):
        config = {'ticks': 11, 'traffic': 4, 'workers': 6, 'capacity': 3, 'queue_limit': 58, 'cache': 100, 'db_capacity': 34, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1389}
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

    def test_workload_1390(self):
        config = {'ticks': 12, 'traffic': 54, 'workers': 7, 'capacity': 5, 'queue_limit': 18, 'cache': 25, 'db_capacity': 48, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1390}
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

    def test_workload_1391(self):
        config = {'ticks': 6, 'traffic': 67, 'workers': 7, 'capacity': 4, 'queue_limit': 0, 'cache': 25, 'db_capacity': 47, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1391}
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

    def test_workload_1392(self):
        config = {'ticks': 7, 'traffic': 19, 'workers': 7, 'capacity': 7, 'queue_limit': 45, 'cache': 100, 'db_capacity': 55, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1392}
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

    def test_workload_1393(self):
        config = {'ticks': 13, 'traffic': 8, 'workers': 4, 'capacity': 6, 'queue_limit': 12, 'cache': 0, 'db_capacity': 38, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1393}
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

    def test_workload_1394(self):
        config = {'ticks': 13, 'traffic': 3, 'workers': 4, 'capacity': 14, 'queue_limit': 0, 'cache': 100, 'db_capacity': 41, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1394}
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

    def test_workload_1395(self):
        config = {'ticks': 6, 'traffic': 28, 'workers': 4, 'capacity': 9, 'queue_limit': 27, 'cache': 0, 'db_capacity': 14, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1395}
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

    def test_workload_1396(self):
        config = {'ticks': 3, 'traffic': 10, 'workers': 5, 'capacity': 1, 'queue_limit': 39, 'cache': 100, 'db_capacity': 30, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 1396}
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

    def test_workload_1397(self):
        config = {'ticks': 13, 'traffic': 32, 'workers': 5, 'capacity': 8, 'queue_limit': 15, 'cache': 100, 'db_capacity': 13, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 1397}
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

    def test_workload_1398(self):
        config = {'ticks': 13, 'traffic': 42, 'workers': 5, 'capacity': 15, 'queue_limit': 39, 'cache': 25, 'db_capacity': 44, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 1398}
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

    def test_workload_1399(self):
        config = {'ticks': 11, 'traffic': 8, 'workers': 3, 'capacity': 13, 'queue_limit': 2, 'cache': 100, 'db_capacity': 12, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 1399}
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

