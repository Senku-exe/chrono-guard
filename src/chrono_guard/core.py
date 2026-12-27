from __future__ import annotations

import math
from typing import Dict, List, Tuple

def wilson_interval(k: int, n: int, z: float = 1.959963984540054) -> Tuple[float, float]:
    if n == 0:
        return (0.0, 0.0)
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / denom
    half = z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n) / denom
    return (max(0.0, round(center - half, 4)), min(1.0, round(center + half, 4)))

def analyze_runs(runs: List[Dict]) -> dict:
    """
    runs: list of dicts [{"run_id": "...", "results": [{"name": "...", "passed": bool, "duration_ms": float}]}]
    """
    history: Dict[str, List[Tuple[bool, float]]] = {}
    for run in runs:
        for t in run.get("results", []):
            history.setdefault(t["name"], []).append((bool(t["passed"]), float(t.get("duration_ms", 0.0))))

    tests_out = []
    flaky_count = fail_count = drift_count = 0
    for name, records in sorted(history.items()):
        n = len(records)
        fails = sum(1 for ok, _ in records if not ok)
        flips = sum(1 for i in range(1, n) if records[i][0] != records[i - 1][0])
        flip_rate = flips / max(n - 1, 1)
        lo, hi = wilson_interval(fails, n)
        durs = [d for _, d in records]
        timing_z = 0.0
        if len(durs) >= 4:
            base = durs[:-1]
            mean = sum(base) / len(base)
            var = sum((x - mean) ** 2 for x in base) / max(len(base) - 1, 1)
            sd = math.sqrt(var)
            if sd > 1e-6:
                timing_z = (durs[-1] - mean) / sd
        if fails == 0:
            status = "TIMING_DRIFT" if timing_z >= 3.0 else "STABLE_PASS"
        elif fails == n:
            status = "ALWAYS_FAIL"
        else:
            status = "FLAKY"
        if status == "FLAKY":
            flaky_count += 1
        elif status == "ALWAYS_FAIL":
            fail_count += 1
        elif status == "TIMING_DRIFT":
            drift_count += 1
        tests_out.append({
            "name": name,
            "runs": n,
            "failures": fails,
            "failure_rate": round(fails / n, 4),
            "wilson_95_ci": [lo, hi],
            "flip_rate": round(flip_rate, 4),
            "latest_duration_ms": round(durs[-1], 2),
            "duration_zscore": round(timing_z, 2),
            "status": status,
        })
    return {
        "total_tests": len(tests_out),
        "flaky": flaky_count,
        "always_fail": fail_count,
        "timing_drift": drift_count,
        "tests": tests_out,
    }
