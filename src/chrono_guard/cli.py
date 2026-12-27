from __future__ import annotations

import argparse
import json
from pathlib import Path
from .core import analyze_runs

def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="chrono-guard", description="Flaky-test & timing-drift detector.")
    sub = p.add_subparsers(dest="cmd", required=True)
    an = sub.add_parser("analyze", help="Analyze test-run history JSON")
    an.add_argument("path")
    an.add_argument("--json", action="store_true")
    an.add_argument("--fail-on-flaky", action="store_true")
    args = p.parse_args(argv)
    data = json.loads(Path(args.path).read_text(encoding="utf-8"))
    res = analyze_runs(data)
    if args.json:
        print(json.dumps(res, indent=2))
    else:
        print(f"Tests: {res['total_tests']} | Flaky: {res['flaky']} | Always Fail: {res['always_fail']} | Timing Drift: {res['timing_drift']}")
        for t in res["tests"]:
            if t["status"] != "STABLE_PASS":
                print(f"  [{t['status']}] {t['name']} (fail={t['failure_rate']:.0%}, CI={t['wilson_95_ci']}, z={t['duration_zscore']})")
    return 1 if (args.fail_on_flaky and res["flaky"] > 0) or res["always_fail"] > 0 else 0
