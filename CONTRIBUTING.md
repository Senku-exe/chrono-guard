# Contributing to `chrono-guard`

Deterministic flaky-test root-cause analyzer with Wilson score confidence intervals and runtime drift detection for CI.

This project follows the [Senku.exe Contributing Guidelines](https://github.com/Senku-exe/.github/blob/main/CONTRIBUTING.md).

## Local Setup & Verification

```bash
git clone https://github.com/Senku-exe/chrono-guard.git
cd chrono-guard
python -m pip install -e .
python -m unittest discover -s tests -v
```

## Standards

- Keep runtime dependencies at zero (`dependencies = []`).
- Preserve deterministic outputs and clear CLI exit codes.
- Add unit tests for every bug fix or feature.
- Never commit secrets, tokens, or `.env` values.
