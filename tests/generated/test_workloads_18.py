import unittest
from engine import simulate

class WorkloadBenchmarks(unittest.TestCase):
    def test_workload_3600(self):
        config = {'ticks': 8, 'traffic': 64, 'workers': 8, 'capacity': 5, 'queue_limit': 25, 'cache': 0, 'db_capacity': 29, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3600}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3601(self):
        config = {'ticks': 6, 'traffic': 58, 'workers': 4, 'capacity': 15, 'queue_limit': 43, 'cache': 25, 'db_capacity': 5, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3601}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3602(self):
        config = {'ticks': 12, 'traffic': 70, 'workers': 3, 'capacity': 7, 'queue_limit': 38, 'cache': 100, 'db_capacity': 37, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3602}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3603(self):
        config = {'ticks': 3, 'traffic': 18, 'workers': 6, 'capacity': 7, 'queue_limit': 18, 'cache': 25, 'db_capacity': 44, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3603}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3604(self):
        config = {'ticks': 9, 'traffic': 30, 'workers': 7, 'capacity': 1, 'queue_limit': 45, 'cache': 0, 'db_capacity': 41, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3604}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3605(self):
        config = {'ticks': 1, 'traffic': 38, 'workers': 4, 'capacity': 7, 'queue_limit': 30, 'cache': 100, 'db_capacity': 26, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3605}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3606(self):
        config = {'ticks': 13, 'traffic': 39, 'workers': 5, 'capacity': 10, 'queue_limit': 17, 'cache': 50, 'db_capacity': 18, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3606}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3607(self):
        config = {'ticks': 13, 'traffic': 64, 'workers': 4, 'capacity': 15, 'queue_limit': 7, 'cache': 50, 'db_capacity': 34, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3607}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3608(self):
        config = {'ticks': 4, 'traffic': 41, 'workers': 3, 'capacity': 6, 'queue_limit': 23, 'cache': 50, 'db_capacity': 20, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3608}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3609(self):
        config = {'ticks': 8, 'traffic': 22, 'workers': 1, 'capacity': 7, 'queue_limit': 18, 'cache': 100, 'db_capacity': 28, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3609}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3610(self):
        config = {'ticks': 6, 'traffic': 53, 'workers': 5, 'capacity': 7, 'queue_limit': 28, 'cache': 50, 'db_capacity': 41, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3610}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3611(self):
        config = {'ticks': 14, 'traffic': 62, 'workers': 5, 'capacity': 7, 'queue_limit': 10, 'cache': 0, 'db_capacity': 7, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3611}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3612(self):
        config = {'ticks': 2, 'traffic': 23, 'workers': 4, 'capacity': 13, 'queue_limit': 52, 'cache': 100, 'db_capacity': 42, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3612}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3613(self):
        config = {'ticks': 7, 'traffic': 14, 'workers': 6, 'capacity': 13, 'queue_limit': 14, 'cache': 0, 'db_capacity': 51, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3613}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3614(self):
        config = {'ticks': 4, 'traffic': 51, 'workers': 5, 'capacity': 11, 'queue_limit': 42, 'cache': 50, 'db_capacity': 12, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3614}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3615(self):
        config = {'ticks': 8, 'traffic': 49, 'workers': 2, 'capacity': 8, 'queue_limit': 3, 'cache': 25, 'db_capacity': 30, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3615}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3616(self):
        config = {'ticks': 2, 'traffic': 34, 'workers': 6, 'capacity': 4, 'queue_limit': 9, 'cache': 0, 'db_capacity': 19, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3616}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3617(self):
        config = {'ticks': 8, 'traffic': 38, 'workers': 6, 'capacity': 15, 'queue_limit': 13, 'cache': 100, 'db_capacity': 37, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3617}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3618(self):
        config = {'ticks': 4, 'traffic': 40, 'workers': 1, 'capacity': 2, 'queue_limit': 34, 'cache': 100, 'db_capacity': 4, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3618}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3619(self):
        config = {'ticks': 7, 'traffic': 18, 'workers': 6, 'capacity': 4, 'queue_limit': 27, 'cache': 25, 'db_capacity': 2, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3619}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3620(self):
        config = {'ticks': 1, 'traffic': 48, 'workers': 2, 'capacity': 12, 'queue_limit': 49, 'cache': 25, 'db_capacity': 60, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3620}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3621(self):
        config = {'ticks': 12, 'traffic': 49, 'workers': 7, 'capacity': 8, 'queue_limit': 3, 'cache': 25, 'db_capacity': 21, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3621}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3622(self):
        config = {'ticks': 1, 'traffic': 6, 'workers': 5, 'capacity': 5, 'queue_limit': 45, 'cache': 0, 'db_capacity': 54, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3622}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3623(self):
        config = {'ticks': 8, 'traffic': 30, 'workers': 3, 'capacity': 13, 'queue_limit': 23, 'cache': 0, 'db_capacity': 55, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3623}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3624(self):
        config = {'ticks': 5, 'traffic': 45, 'workers': 3, 'capacity': 5, 'queue_limit': 30, 'cache': 0, 'db_capacity': 59, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3624}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3625(self):
        config = {'ticks': 8, 'traffic': 26, 'workers': 7, 'capacity': 6, 'queue_limit': 52, 'cache': 25, 'db_capacity': 53, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3625}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3626(self):
        config = {'ticks': 6, 'traffic': 16, 'workers': 1, 'capacity': 5, 'queue_limit': 60, 'cache': 25, 'db_capacity': 43, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3626}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3627(self):
        config = {'ticks': 9, 'traffic': 57, 'workers': 1, 'capacity': 9, 'queue_limit': 14, 'cache': 100, 'db_capacity': 36, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3627}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3628(self):
        config = {'ticks': 8, 'traffic': 18, 'workers': 4, 'capacity': 1, 'queue_limit': 31, 'cache': 0, 'db_capacity': 48, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3628}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3629(self):
        config = {'ticks': 13, 'traffic': 8, 'workers': 7, 'capacity': 7, 'queue_limit': 26, 'cache': 25, 'db_capacity': 25, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3629}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3630(self):
        config = {'ticks': 11, 'traffic': 18, 'workers': 6, 'capacity': 15, 'queue_limit': 32, 'cache': 100, 'db_capacity': 56, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3630}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3631(self):
        config = {'ticks': 8, 'traffic': 38, 'workers': 3, 'capacity': 7, 'queue_limit': 60, 'cache': 0, 'db_capacity': 56, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3631}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3632(self):
        config = {'ticks': 9, 'traffic': 12, 'workers': 2, 'capacity': 4, 'queue_limit': 30, 'cache': 25, 'db_capacity': 12, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3632}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3633(self):
        config = {'ticks': 3, 'traffic': 5, 'workers': 2, 'capacity': 12, 'queue_limit': 4, 'cache': 50, 'db_capacity': 7, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3633}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3634(self):
        config = {'ticks': 7, 'traffic': 35, 'workers': 5, 'capacity': 14, 'queue_limit': 13, 'cache': 100, 'db_capacity': 19, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3634}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3635(self):
        config = {'ticks': 3, 'traffic': 68, 'workers': 3, 'capacity': 15, 'queue_limit': 40, 'cache': 25, 'db_capacity': 43, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3635}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3636(self):
        config = {'ticks': 11, 'traffic': 70, 'workers': 4, 'capacity': 2, 'queue_limit': 36, 'cache': 50, 'db_capacity': 53, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3636}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3637(self):
        config = {'ticks': 5, 'traffic': 41, 'workers': 3, 'capacity': 13, 'queue_limit': 24, 'cache': 50, 'db_capacity': 16, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3637}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3638(self):
        config = {'ticks': 1, 'traffic': 48, 'workers': 5, 'capacity': 12, 'queue_limit': 49, 'cache': 0, 'db_capacity': 46, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3638}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3639(self):
        config = {'ticks': 2, 'traffic': 11, 'workers': 7, 'capacity': 11, 'queue_limit': 33, 'cache': 0, 'db_capacity': 55, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3639}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3640(self):
        config = {'ticks': 1, 'traffic': 12, 'workers': 5, 'capacity': 15, 'queue_limit': 57, 'cache': 25, 'db_capacity': 9, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3640}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3641(self):
        config = {'ticks': 13, 'traffic': 39, 'workers': 7, 'capacity': 2, 'queue_limit': 4, 'cache': 100, 'db_capacity': 31, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3641}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3642(self):
        config = {'ticks': 6, 'traffic': 2, 'workers': 7, 'capacity': 3, 'queue_limit': 59, 'cache': 25, 'db_capacity': 29, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3642}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3643(self):
        config = {'ticks': 4, 'traffic': 15, 'workers': 8, 'capacity': 2, 'queue_limit': 43, 'cache': 25, 'db_capacity': 36, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3643}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3644(self):
        config = {'ticks': 6, 'traffic': 61, 'workers': 4, 'capacity': 6, 'queue_limit': 16, 'cache': 25, 'db_capacity': 29, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3644}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3645(self):
        config = {'ticks': 3, 'traffic': 21, 'workers': 3, 'capacity': 9, 'queue_limit': 20, 'cache': 50, 'db_capacity': 55, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3645}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3646(self):
        config = {'ticks': 9, 'traffic': 37, 'workers': 5, 'capacity': 10, 'queue_limit': 9, 'cache': 25, 'db_capacity': 43, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3646}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3647(self):
        config = {'ticks': 11, 'traffic': 23, 'workers': 1, 'capacity': 5, 'queue_limit': 57, 'cache': 25, 'db_capacity': 52, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3647}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3648(self):
        config = {'ticks': 5, 'traffic': 49, 'workers': 8, 'capacity': 1, 'queue_limit': 60, 'cache': 50, 'db_capacity': 38, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3648}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3649(self):
        config = {'ticks': 8, 'traffic': 55, 'workers': 7, 'capacity': 7, 'queue_limit': 12, 'cache': 100, 'db_capacity': 3, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3649}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3650(self):
        config = {'ticks': 4, 'traffic': 44, 'workers': 2, 'capacity': 13, 'queue_limit': 14, 'cache': 25, 'db_capacity': 37, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3650}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3651(self):
        config = {'ticks': 10, 'traffic': 17, 'workers': 2, 'capacity': 11, 'queue_limit': 49, 'cache': 100, 'db_capacity': 36, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3651}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3652(self):
        config = {'ticks': 4, 'traffic': 31, 'workers': 5, 'capacity': 2, 'queue_limit': 60, 'cache': 0, 'db_capacity': 60, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3652}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3653(self):
        config = {'ticks': 13, 'traffic': 37, 'workers': 7, 'capacity': 8, 'queue_limit': 9, 'cache': 50, 'db_capacity': 5, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3653}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3654(self):
        config = {'ticks': 12, 'traffic': 5, 'workers': 5, 'capacity': 8, 'queue_limit': 24, 'cache': 25, 'db_capacity': 20, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3654}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3655(self):
        config = {'ticks': 6, 'traffic': 33, 'workers': 8, 'capacity': 9, 'queue_limit': 32, 'cache': 0, 'db_capacity': 54, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3655}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3656(self):
        config = {'ticks': 1, 'traffic': 55, 'workers': 3, 'capacity': 5, 'queue_limit': 39, 'cache': 25, 'db_capacity': 28, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3656}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3657(self):
        config = {'ticks': 6, 'traffic': 6, 'workers': 5, 'capacity': 8, 'queue_limit': 32, 'cache': 50, 'db_capacity': 29, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3657}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3658(self):
        config = {'ticks': 12, 'traffic': 6, 'workers': 3, 'capacity': 8, 'queue_limit': 13, 'cache': 50, 'db_capacity': 13, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3658}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3659(self):
        config = {'ticks': 10, 'traffic': 29, 'workers': 4, 'capacity': 8, 'queue_limit': 41, 'cache': 50, 'db_capacity': 57, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3659}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3660(self):
        config = {'ticks': 9, 'traffic': 45, 'workers': 1, 'capacity': 13, 'queue_limit': 28, 'cache': 0, 'db_capacity': 17, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3660}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3661(self):
        config = {'ticks': 4, 'traffic': 28, 'workers': 2, 'capacity': 8, 'queue_limit': 38, 'cache': 25, 'db_capacity': 3, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3661}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3662(self):
        config = {'ticks': 12, 'traffic': 38, 'workers': 2, 'capacity': 8, 'queue_limit': 49, 'cache': 100, 'db_capacity': 25, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3662}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3663(self):
        config = {'ticks': 7, 'traffic': 62, 'workers': 4, 'capacity': 14, 'queue_limit': 31, 'cache': 25, 'db_capacity': 34, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3663}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3664(self):
        config = {'ticks': 14, 'traffic': 69, 'workers': 1, 'capacity': 5, 'queue_limit': 8, 'cache': 100, 'db_capacity': 42, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3664}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3665(self):
        config = {'ticks': 1, 'traffic': 44, 'workers': 4, 'capacity': 13, 'queue_limit': 26, 'cache': 50, 'db_capacity': 6, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3665}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3666(self):
        config = {'ticks': 13, 'traffic': 31, 'workers': 6, 'capacity': 7, 'queue_limit': 42, 'cache': 0, 'db_capacity': 35, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3666}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3667(self):
        config = {'ticks': 13, 'traffic': 13, 'workers': 3, 'capacity': 6, 'queue_limit': 47, 'cache': 100, 'db_capacity': 54, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3667}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3668(self):
        config = {'ticks': 5, 'traffic': 61, 'workers': 1, 'capacity': 6, 'queue_limit': 53, 'cache': 25, 'db_capacity': 54, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3668}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3669(self):
        config = {'ticks': 8, 'traffic': 49, 'workers': 4, 'capacity': 5, 'queue_limit': 1, 'cache': 100, 'db_capacity': 4, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3669}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3670(self):
        config = {'ticks': 10, 'traffic': 2, 'workers': 4, 'capacity': 13, 'queue_limit': 48, 'cache': 0, 'db_capacity': 5, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3670}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3671(self):
        config = {'ticks': 7, 'traffic': 36, 'workers': 6, 'capacity': 8, 'queue_limit': 49, 'cache': 100, 'db_capacity': 14, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3671}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3672(self):
        config = {'ticks': 3, 'traffic': 49, 'workers': 2, 'capacity': 15, 'queue_limit': 4, 'cache': 50, 'db_capacity': 31, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3672}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3673(self):
        config = {'ticks': 3, 'traffic': 23, 'workers': 3, 'capacity': 8, 'queue_limit': 37, 'cache': 100, 'db_capacity': 28, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3673}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3674(self):
        config = {'ticks': 14, 'traffic': 3, 'workers': 6, 'capacity': 11, 'queue_limit': 14, 'cache': 25, 'db_capacity': 17, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3674}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3675(self):
        config = {'ticks': 1, 'traffic': 60, 'workers': 6, 'capacity': 6, 'queue_limit': 34, 'cache': 0, 'db_capacity': 58, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3675}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3676(self):
        config = {'ticks': 8, 'traffic': 4, 'workers': 3, 'capacity': 1, 'queue_limit': 38, 'cache': 50, 'db_capacity': 6, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3676}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3677(self):
        config = {'ticks': 12, 'traffic': 66, 'workers': 7, 'capacity': 1, 'queue_limit': 9, 'cache': 50, 'db_capacity': 15, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3677}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3678(self):
        config = {'ticks': 6, 'traffic': 4, 'workers': 1, 'capacity': 12, 'queue_limit': 40, 'cache': 0, 'db_capacity': 9, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3678}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3679(self):
        config = {'ticks': 13, 'traffic': 17, 'workers': 7, 'capacity': 13, 'queue_limit': 3, 'cache': 100, 'db_capacity': 5, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3679}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3680(self):
        config = {'ticks': 4, 'traffic': 61, 'workers': 5, 'capacity': 8, 'queue_limit': 30, 'cache': 0, 'db_capacity': 55, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3680}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3681(self):
        config = {'ticks': 15, 'traffic': 35, 'workers': 8, 'capacity': 2, 'queue_limit': 17, 'cache': 0, 'db_capacity': 37, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3681}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3682(self):
        config = {'ticks': 8, 'traffic': 28, 'workers': 6, 'capacity': 9, 'queue_limit': 38, 'cache': 100, 'db_capacity': 36, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3682}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3683(self):
        config = {'ticks': 13, 'traffic': 39, 'workers': 1, 'capacity': 4, 'queue_limit': 49, 'cache': 50, 'db_capacity': 13, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3683}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3684(self):
        config = {'ticks': 5, 'traffic': 19, 'workers': 5, 'capacity': 4, 'queue_limit': 44, 'cache': 0, 'db_capacity': 11, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3684}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3685(self):
        config = {'ticks': 3, 'traffic': 16, 'workers': 7, 'capacity': 4, 'queue_limit': 55, 'cache': 50, 'db_capacity': 52, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3685}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3686(self):
        config = {'ticks': 14, 'traffic': 40, 'workers': 1, 'capacity': 13, 'queue_limit': 40, 'cache': 100, 'db_capacity': 27, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3686}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3687(self):
        config = {'ticks': 5, 'traffic': 32, 'workers': 4, 'capacity': 8, 'queue_limit': 39, 'cache': 0, 'db_capacity': 4, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3687}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3688(self):
        config = {'ticks': 10, 'traffic': 3, 'workers': 2, 'capacity': 4, 'queue_limit': 17, 'cache': 0, 'db_capacity': 12, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3688}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3689(self):
        config = {'ticks': 6, 'traffic': 40, 'workers': 6, 'capacity': 8, 'queue_limit': 46, 'cache': 50, 'db_capacity': 44, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3689}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3690(self):
        config = {'ticks': 8, 'traffic': 49, 'workers': 1, 'capacity': 2, 'queue_limit': 58, 'cache': 0, 'db_capacity': 42, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3690}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3691(self):
        config = {'ticks': 2, 'traffic': 63, 'workers': 7, 'capacity': 6, 'queue_limit': 37, 'cache': 0, 'db_capacity': 49, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3691}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3692(self):
        config = {'ticks': 7, 'traffic': 50, 'workers': 3, 'capacity': 3, 'queue_limit': 41, 'cache': 50, 'db_capacity': 25, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3692}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3693(self):
        config = {'ticks': 8, 'traffic': 43, 'workers': 2, 'capacity': 11, 'queue_limit': 29, 'cache': 50, 'db_capacity': 27, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3693}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3694(self):
        config = {'ticks': 11, 'traffic': 3, 'workers': 5, 'capacity': 10, 'queue_limit': 25, 'cache': 0, 'db_capacity': 40, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3694}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3695(self):
        config = {'ticks': 13, 'traffic': 21, 'workers': 3, 'capacity': 14, 'queue_limit': 28, 'cache': 25, 'db_capacity': 25, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3695}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3696(self):
        config = {'ticks': 13, 'traffic': 13, 'workers': 5, 'capacity': 14, 'queue_limit': 15, 'cache': 50, 'db_capacity': 58, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3696}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3697(self):
        config = {'ticks': 12, 'traffic': 63, 'workers': 2, 'capacity': 11, 'queue_limit': 60, 'cache': 25, 'db_capacity': 31, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3697}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3698(self):
        config = {'ticks': 4, 'traffic': 38, 'workers': 7, 'capacity': 5, 'queue_limit': 27, 'cache': 0, 'db_capacity': 29, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3698}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3699(self):
        config = {'ticks': 7, 'traffic': 55, 'workers': 8, 'capacity': 7, 'queue_limit': 22, 'cache': 25, 'db_capacity': 59, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3699}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3700(self):
        config = {'ticks': 5, 'traffic': 55, 'workers': 6, 'capacity': 2, 'queue_limit': 32, 'cache': 25, 'db_capacity': 59, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3700}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3701(self):
        config = {'ticks': 2, 'traffic': 55, 'workers': 3, 'capacity': 7, 'queue_limit': 3, 'cache': 100, 'db_capacity': 19, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3701}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3702(self):
        config = {'ticks': 8, 'traffic': 63, 'workers': 5, 'capacity': 15, 'queue_limit': 31, 'cache': 0, 'db_capacity': 26, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3702}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3703(self):
        config = {'ticks': 3, 'traffic': 12, 'workers': 3, 'capacity': 5, 'queue_limit': 45, 'cache': 50, 'db_capacity': 19, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3703}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3704(self):
        config = {'ticks': 1, 'traffic': 55, 'workers': 3, 'capacity': 2, 'queue_limit': 14, 'cache': 100, 'db_capacity': 19, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3704}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3705(self):
        config = {'ticks': 7, 'traffic': 25, 'workers': 2, 'capacity': 4, 'queue_limit': 36, 'cache': 25, 'db_capacity': 8, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3705}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3706(self):
        config = {'ticks': 14, 'traffic': 54, 'workers': 8, 'capacity': 6, 'queue_limit': 17, 'cache': 50, 'db_capacity': 24, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3706}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3707(self):
        config = {'ticks': 10, 'traffic': 46, 'workers': 1, 'capacity': 8, 'queue_limit': 54, 'cache': 0, 'db_capacity': 48, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3707}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3708(self):
        config = {'ticks': 2, 'traffic': 48, 'workers': 5, 'capacity': 15, 'queue_limit': 11, 'cache': 25, 'db_capacity': 40, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3708}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3709(self):
        config = {'ticks': 1, 'traffic': 3, 'workers': 5, 'capacity': 13, 'queue_limit': 22, 'cache': 100, 'db_capacity': 8, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3709}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3710(self):
        config = {'ticks': 11, 'traffic': 29, 'workers': 7, 'capacity': 10, 'queue_limit': 27, 'cache': 50, 'db_capacity': 58, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3710}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3711(self):
        config = {'ticks': 5, 'traffic': 10, 'workers': 7, 'capacity': 3, 'queue_limit': 7, 'cache': 0, 'db_capacity': 1, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3711}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3712(self):
        config = {'ticks': 1, 'traffic': 13, 'workers': 4, 'capacity': 15, 'queue_limit': 23, 'cache': 50, 'db_capacity': 29, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3712}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3713(self):
        config = {'ticks': 8, 'traffic': 19, 'workers': 6, 'capacity': 14, 'queue_limit': 27, 'cache': 25, 'db_capacity': 60, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3713}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3714(self):
        config = {'ticks': 7, 'traffic': 62, 'workers': 2, 'capacity': 8, 'queue_limit': 28, 'cache': 100, 'db_capacity': 44, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3714}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3715(self):
        config = {'ticks': 7, 'traffic': 55, 'workers': 5, 'capacity': 2, 'queue_limit': 29, 'cache': 100, 'db_capacity': 1, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3715}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3716(self):
        config = {'ticks': 15, 'traffic': 22, 'workers': 8, 'capacity': 7, 'queue_limit': 51, 'cache': 50, 'db_capacity': 12, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3716}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3717(self):
        config = {'ticks': 4, 'traffic': 47, 'workers': 8, 'capacity': 10, 'queue_limit': 30, 'cache': 100, 'db_capacity': 21, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3717}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3718(self):
        config = {'ticks': 13, 'traffic': 1, 'workers': 8, 'capacity': 9, 'queue_limit': 17, 'cache': 100, 'db_capacity': 11, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3718}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3719(self):
        config = {'ticks': 4, 'traffic': 43, 'workers': 2, 'capacity': 14, 'queue_limit': 59, 'cache': 50, 'db_capacity': 25, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3719}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3720(self):
        config = {'ticks': 15, 'traffic': 3, 'workers': 2, 'capacity': 11, 'queue_limit': 36, 'cache': 100, 'db_capacity': 9, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3720}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3721(self):
        config = {'ticks': 2, 'traffic': 6, 'workers': 4, 'capacity': 2, 'queue_limit': 11, 'cache': 100, 'db_capacity': 19, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3721}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3722(self):
        config = {'ticks': 1, 'traffic': 63, 'workers': 8, 'capacity': 4, 'queue_limit': 43, 'cache': 50, 'db_capacity': 37, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3722}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3723(self):
        config = {'ticks': 15, 'traffic': 53, 'workers': 2, 'capacity': 3, 'queue_limit': 7, 'cache': 100, 'db_capacity': 7, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3723}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3724(self):
        config = {'ticks': 8, 'traffic': 4, 'workers': 3, 'capacity': 11, 'queue_limit': 7, 'cache': 0, 'db_capacity': 9, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3724}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3725(self):
        config = {'ticks': 4, 'traffic': 29, 'workers': 1, 'capacity': 6, 'queue_limit': 52, 'cache': 0, 'db_capacity': 33, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3725}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3726(self):
        config = {'ticks': 5, 'traffic': 15, 'workers': 1, 'capacity': 14, 'queue_limit': 23, 'cache': 25, 'db_capacity': 53, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3726}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3727(self):
        config = {'ticks': 1, 'traffic': 7, 'workers': 3, 'capacity': 15, 'queue_limit': 42, 'cache': 0, 'db_capacity': 44, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3727}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3728(self):
        config = {'ticks': 10, 'traffic': 34, 'workers': 7, 'capacity': 5, 'queue_limit': 22, 'cache': 100, 'db_capacity': 15, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3728}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3729(self):
        config = {'ticks': 2, 'traffic': 53, 'workers': 3, 'capacity': 11, 'queue_limit': 58, 'cache': 0, 'db_capacity': 15, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3729}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3730(self):
        config = {'ticks': 14, 'traffic': 45, 'workers': 8, 'capacity': 1, 'queue_limit': 59, 'cache': 100, 'db_capacity': 4, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3730}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3731(self):
        config = {'ticks': 7, 'traffic': 41, 'workers': 3, 'capacity': 12, 'queue_limit': 8, 'cache': 50, 'db_capacity': 28, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3731}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3732(self):
        config = {'ticks': 2, 'traffic': 47, 'workers': 1, 'capacity': 2, 'queue_limit': 11, 'cache': 25, 'db_capacity': 47, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3732}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3733(self):
        config = {'ticks': 4, 'traffic': 23, 'workers': 8, 'capacity': 13, 'queue_limit': 28, 'cache': 25, 'db_capacity': 45, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3733}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3734(self):
        config = {'ticks': 8, 'traffic': 55, 'workers': 5, 'capacity': 10, 'queue_limit': 15, 'cache': 0, 'db_capacity': 54, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3734}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3735(self):
        config = {'ticks': 1, 'traffic': 46, 'workers': 5, 'capacity': 11, 'queue_limit': 41, 'cache': 25, 'db_capacity': 47, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3735}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3736(self):
        config = {'ticks': 11, 'traffic': 38, 'workers': 4, 'capacity': 11, 'queue_limit': 19, 'cache': 25, 'db_capacity': 26, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3736}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3737(self):
        config = {'ticks': 15, 'traffic': 58, 'workers': 8, 'capacity': 4, 'queue_limit': 19, 'cache': 100, 'db_capacity': 32, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3737}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3738(self):
        config = {'ticks': 1, 'traffic': 18, 'workers': 3, 'capacity': 4, 'queue_limit': 48, 'cache': 25, 'db_capacity': 9, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3738}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3739(self):
        config = {'ticks': 12, 'traffic': 51, 'workers': 2, 'capacity': 3, 'queue_limit': 25, 'cache': 25, 'db_capacity': 59, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3739}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3740(self):
        config = {'ticks': 8, 'traffic': 46, 'workers': 3, 'capacity': 4, 'queue_limit': 42, 'cache': 100, 'db_capacity': 31, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3740}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3741(self):
        config = {'ticks': 10, 'traffic': 34, 'workers': 2, 'capacity': 6, 'queue_limit': 38, 'cache': 0, 'db_capacity': 25, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3741}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3742(self):
        config = {'ticks': 3, 'traffic': 65, 'workers': 5, 'capacity': 5, 'queue_limit': 44, 'cache': 0, 'db_capacity': 19, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3742}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3743(self):
        config = {'ticks': 13, 'traffic': 48, 'workers': 5, 'capacity': 12, 'queue_limit': 52, 'cache': 50, 'db_capacity': 59, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3743}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3744(self):
        config = {'ticks': 1, 'traffic': 31, 'workers': 6, 'capacity': 14, 'queue_limit': 0, 'cache': 0, 'db_capacity': 38, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3744}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3745(self):
        config = {'ticks': 7, 'traffic': 53, 'workers': 3, 'capacity': 2, 'queue_limit': 53, 'cache': 100, 'db_capacity': 46, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3745}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3746(self):
        config = {'ticks': 8, 'traffic': 63, 'workers': 4, 'capacity': 11, 'queue_limit': 28, 'cache': 0, 'db_capacity': 48, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3746}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3747(self):
        config = {'ticks': 11, 'traffic': 50, 'workers': 2, 'capacity': 10, 'queue_limit': 19, 'cache': 50, 'db_capacity': 15, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3747}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3748(self):
        config = {'ticks': 14, 'traffic': 61, 'workers': 2, 'capacity': 11, 'queue_limit': 45, 'cache': 25, 'db_capacity': 6, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3748}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3749(self):
        config = {'ticks': 9, 'traffic': 15, 'workers': 6, 'capacity': 10, 'queue_limit': 15, 'cache': 25, 'db_capacity': 13, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3749}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3750(self):
        config = {'ticks': 12, 'traffic': 50, 'workers': 6, 'capacity': 15, 'queue_limit': 9, 'cache': 100, 'db_capacity': 48, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3750}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3751(self):
        config = {'ticks': 1, 'traffic': 67, 'workers': 7, 'capacity': 7, 'queue_limit': 28, 'cache': 100, 'db_capacity': 20, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3751}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3752(self):
        config = {'ticks': 1, 'traffic': 26, 'workers': 2, 'capacity': 9, 'queue_limit': 22, 'cache': 50, 'db_capacity': 33, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3752}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3753(self):
        config = {'ticks': 2, 'traffic': 16, 'workers': 8, 'capacity': 4, 'queue_limit': 56, 'cache': 50, 'db_capacity': 45, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3753}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3754(self):
        config = {'ticks': 5, 'traffic': 44, 'workers': 4, 'capacity': 8, 'queue_limit': 31, 'cache': 50, 'db_capacity': 59, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3754}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3755(self):
        config = {'ticks': 15, 'traffic': 12, 'workers': 5, 'capacity': 12, 'queue_limit': 44, 'cache': 100, 'db_capacity': 18, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3755}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3756(self):
        config = {'ticks': 1, 'traffic': 70, 'workers': 4, 'capacity': 8, 'queue_limit': 48, 'cache': 0, 'db_capacity': 19, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3756}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3757(self):
        config = {'ticks': 15, 'traffic': 34, 'workers': 6, 'capacity': 3, 'queue_limit': 15, 'cache': 50, 'db_capacity': 31, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3757}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3758(self):
        config = {'ticks': 1, 'traffic': 51, 'workers': 7, 'capacity': 6, 'queue_limit': 3, 'cache': 50, 'db_capacity': 1, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3758}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3759(self):
        config = {'ticks': 10, 'traffic': 70, 'workers': 1, 'capacity': 15, 'queue_limit': 5, 'cache': 25, 'db_capacity': 28, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3759}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3760(self):
        config = {'ticks': 12, 'traffic': 25, 'workers': 2, 'capacity': 5, 'queue_limit': 1, 'cache': 100, 'db_capacity': 27, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3760}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3761(self):
        config = {'ticks': 3, 'traffic': 54, 'workers': 3, 'capacity': 6, 'queue_limit': 19, 'cache': 100, 'db_capacity': 35, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3761}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3762(self):
        config = {'ticks': 5, 'traffic': 42, 'workers': 3, 'capacity': 7, 'queue_limit': 60, 'cache': 50, 'db_capacity': 8, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3762}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3763(self):
        config = {'ticks': 15, 'traffic': 16, 'workers': 4, 'capacity': 2, 'queue_limit': 51, 'cache': 25, 'db_capacity': 36, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3763}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3764(self):
        config = {'ticks': 11, 'traffic': 27, 'workers': 7, 'capacity': 12, 'queue_limit': 50, 'cache': 25, 'db_capacity': 51, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3764}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3765(self):
        config = {'ticks': 3, 'traffic': 51, 'workers': 2, 'capacity': 3, 'queue_limit': 0, 'cache': 25, 'db_capacity': 6, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3765}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3766(self):
        config = {'ticks': 11, 'traffic': 24, 'workers': 4, 'capacity': 12, 'queue_limit': 23, 'cache': 50, 'db_capacity': 23, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3766}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3767(self):
        config = {'ticks': 13, 'traffic': 65, 'workers': 3, 'capacity': 1, 'queue_limit': 13, 'cache': 100, 'db_capacity': 19, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3767}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3768(self):
        config = {'ticks': 6, 'traffic': 4, 'workers': 2, 'capacity': 1, 'queue_limit': 7, 'cache': 100, 'db_capacity': 32, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3768}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3769(self):
        config = {'ticks': 5, 'traffic': 32, 'workers': 4, 'capacity': 11, 'queue_limit': 32, 'cache': 0, 'db_capacity': 10, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3769}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3770(self):
        config = {'ticks': 2, 'traffic': 40, 'workers': 1, 'capacity': 4, 'queue_limit': 55, 'cache': 25, 'db_capacity': 4, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3770}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3771(self):
        config = {'ticks': 12, 'traffic': 52, 'workers': 7, 'capacity': 11, 'queue_limit': 52, 'cache': 50, 'db_capacity': 1, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3771}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3772(self):
        config = {'ticks': 10, 'traffic': 41, 'workers': 8, 'capacity': 7, 'queue_limit': 44, 'cache': 50, 'db_capacity': 22, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3772}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3773(self):
        config = {'ticks': 3, 'traffic': 14, 'workers': 8, 'capacity': 7, 'queue_limit': 33, 'cache': 0, 'db_capacity': 33, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3773}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3774(self):
        config = {'ticks': 4, 'traffic': 57, 'workers': 2, 'capacity': 3, 'queue_limit': 43, 'cache': 100, 'db_capacity': 34, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3774}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3775(self):
        config = {'ticks': 9, 'traffic': 69, 'workers': 5, 'capacity': 13, 'queue_limit': 10, 'cache': 100, 'db_capacity': 51, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3775}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3776(self):
        config = {'ticks': 15, 'traffic': 14, 'workers': 3, 'capacity': 14, 'queue_limit': 8, 'cache': 100, 'db_capacity': 32, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3776}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3777(self):
        config = {'ticks': 8, 'traffic': 19, 'workers': 1, 'capacity': 15, 'queue_limit': 11, 'cache': 100, 'db_capacity': 24, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3777}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3778(self):
        config = {'ticks': 11, 'traffic': 48, 'workers': 8, 'capacity': 1, 'queue_limit': 59, 'cache': 50, 'db_capacity': 32, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3778}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3779(self):
        config = {'ticks': 3, 'traffic': 68, 'workers': 2, 'capacity': 11, 'queue_limit': 23, 'cache': 0, 'db_capacity': 28, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3779}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3780(self):
        config = {'ticks': 3, 'traffic': 53, 'workers': 6, 'capacity': 14, 'queue_limit': 21, 'cache': 50, 'db_capacity': 23, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3780}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3781(self):
        config = {'ticks': 12, 'traffic': 38, 'workers': 3, 'capacity': 2, 'queue_limit': 26, 'cache': 25, 'db_capacity': 4, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3781}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3782(self):
        config = {'ticks': 12, 'traffic': 10, 'workers': 5, 'capacity': 9, 'queue_limit': 40, 'cache': 50, 'db_capacity': 37, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3782}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3783(self):
        config = {'ticks': 13, 'traffic': 3, 'workers': 2, 'capacity': 5, 'queue_limit': 37, 'cache': 100, 'db_capacity': 44, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3783}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3784(self):
        config = {'ticks': 7, 'traffic': 55, 'workers': 6, 'capacity': 1, 'queue_limit': 16, 'cache': 50, 'db_capacity': 10, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3784}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3785(self):
        config = {'ticks': 11, 'traffic': 5, 'workers': 1, 'capacity': 4, 'queue_limit': 11, 'cache': 0, 'db_capacity': 40, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3785}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3786(self):
        config = {'ticks': 9, 'traffic': 44, 'workers': 5, 'capacity': 8, 'queue_limit': 60, 'cache': 25, 'db_capacity': 42, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3786}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3787(self):
        config = {'ticks': 6, 'traffic': 50, 'workers': 1, 'capacity': 10, 'queue_limit': 14, 'cache': 50, 'db_capacity': 48, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3787}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3788(self):
        config = {'ticks': 13, 'traffic': 7, 'workers': 1, 'capacity': 9, 'queue_limit': 44, 'cache': 0, 'db_capacity': 26, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3788}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3789(self):
        config = {'ticks': 5, 'traffic': 50, 'workers': 5, 'capacity': 5, 'queue_limit': 15, 'cache': 100, 'db_capacity': 29, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3789}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3790(self):
        config = {'ticks': 6, 'traffic': 48, 'workers': 5, 'capacity': 13, 'queue_limit': 34, 'cache': 25, 'db_capacity': 50, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3790}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3791(self):
        config = {'ticks': 14, 'traffic': 57, 'workers': 6, 'capacity': 15, 'queue_limit': 44, 'cache': 0, 'db_capacity': 58, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3791}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3792(self):
        config = {'ticks': 10, 'traffic': 31, 'workers': 5, 'capacity': 9, 'queue_limit': 46, 'cache': 0, 'db_capacity': 52, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3792}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3793(self):
        config = {'ticks': 11, 'traffic': 12, 'workers': 4, 'capacity': 1, 'queue_limit': 41, 'cache': 0, 'db_capacity': 42, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3793}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3794(self):
        config = {'ticks': 5, 'traffic': 56, 'workers': 3, 'capacity': 15, 'queue_limit': 0, 'cache': 100, 'db_capacity': 8, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3794}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3795(self):
        config = {'ticks': 10, 'traffic': 50, 'workers': 7, 'capacity': 4, 'queue_limit': 22, 'cache': 0, 'db_capacity': 42, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3795}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3796(self):
        config = {'ticks': 13, 'traffic': 28, 'workers': 1, 'capacity': 4, 'queue_limit': 55, 'cache': 0, 'db_capacity': 16, 'autoscale': False, 'max_workers': 10, 'pattern': 'steady', 'seed': 3796}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3797(self):
        config = {'ticks': 10, 'traffic': 3, 'workers': 6, 'capacity': 9, 'queue_limit': 47, 'cache': 50, 'db_capacity': 37, 'autoscale': True, 'max_workers': 10, 'pattern': 'burst', 'seed': 3797}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3798(self):
        config = {'ticks': 9, 'traffic': 38, 'workers': 6, 'capacity': 11, 'queue_limit': 49, 'cache': 50, 'db_capacity': 11, 'autoscale': False, 'max_workers': 10, 'pattern': 'ramp', 'seed': 3798}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

    def test_workload_3799(self):
        config = {'ticks': 5, 'traffic': 49, 'workers': 7, 'capacity': 8, 'queue_limit': 44, 'cache': 0, 'db_capacity': 59, 'autoscale': True, 'max_workers': 10, 'pattern': 'random', 'seed': 3799}
        result = simulate(config)
        self.assertEqual(len(result["timeline"]), config["ticks"])
        self.assertEqual(result["total"], result["completed"] + result["dropped"] + result["pending"])
        self.assertEqual(result["total"], sum(r["arrivals"] for r in result["timeline"]))
        self.assertEqual(result["completed"], sum(r["completed"] for r in result["timeline"]))
        self.assertEqual(result["dropped"], sum(r["dropped"] for r in result["timeline"]))
        self.assertEqual(result["cache_hits"], sum(r["cache_hits"] for r in result["timeline"]))
        self.assertTrue(all(r["queued"] <= config["queue_limit"] for r in result["timeline"]))
        self.assertTrue(all(r["completed"] <= r["workers"] * config["capacity"] for r in result["timeline"]))
        self.assertTrue(all(0 <= r["database"] <= 100 for r in result["timeline"]))
        self.assertTrue(all(config["workers"] <= r["workers"] <= config["max_workers"] for r in result["timeline"]))
        self.assertTrue(0 <= result["p95"] <= config["ticks"])

