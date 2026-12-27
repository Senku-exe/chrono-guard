# chrono-guard

[![CI](https://github.com/Senku-exe/chrono-guard/actions/workflows/ci.yml/badge.svg)](https://github.com/Senku-exe/chrono-guard/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-38bdf8?style=flat-square)](LICENSE)
[![Zero Dependency](https://img.shields.io/badge/Dependencies-Zero-34d399?style=flat-square)](pyproject.toml)

Deterministic flaky-test root-cause analyzer with Wilson score confidence intervals and runtime drift detection for CI.

Part of the [**Senku.exe**](https://github.com/Senku-exe) open-source scientific & agentic software engineering lab.

## Features

- Classifies tests as `STABLE_PASS`, `ALWAYS_FAIL`, `FLAKY`, or `TIMING_DRIFT` from multi-run histories.
- Computes exact 95% Wilson score confidence intervals for each test's failure probability.
- Detects runtime latency regressions using z-score drift against historical baseline duration.
- Flags alternating pass/fail oscillation ratios to distinguish intermittent flakes from sustained regressions.
- Supports JSON reports and CI exit gating (`--fail-on-flaky`).

## Quick Start

```bash
git clone https://github.com/Senku-exe/chrono-guard.git
cd chrono-guard
PYTHONPATH=src python -m chrono_guard --help
```

### Example

```bash
PYTHONPATH=src python -m chrono_guard analyze runs.json
```

## Run Tests

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## License

MIT License — see [LICENSE](LICENSE).
