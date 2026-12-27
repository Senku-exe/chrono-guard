import unittest
from chrono_guard.core import analyze_runs, wilson_interval

class TestChronoGuard(unittest.TestCase):
    def test_wilson_bounds(self):
        lo, hi = wilson_interval(0, 10)
        self.assertEqual(lo, 0.0)
        self.assertGreater(hi, 0.2)
        self.assertLess(hi, 0.4)

    def test_classifies_flaky_and_drift(self):
        runs = [
            {"run_id": f"r{i}", "results": [
                {"name": "test_flaky", "passed": i % 2 == 0, "duration_ms": 10},
                {"name": "test_slow", "passed": True, "duration_ms": 10 + (i % 2) * 0.5 if i < 5 else 50},
                {"name": "test_ok", "passed": True, "duration_ms": 5},
                {"name": "test_bad", "passed": False, "duration_ms": 5},
            ]} for i in range(6)
        ]
        res = analyze_runs(runs)
        by_name = {t["name"]: t["status"] for t in res["tests"]}
        self.assertEqual(by_name["test_flaky"], "FLAKY")
        self.assertEqual(by_name["test_slow"], "TIMING_DRIFT")
        self.assertEqual(by_name["test_ok"], "STABLE_PASS")
        self.assertEqual(by_name["test_bad"], "ALWAYS_FAIL")
