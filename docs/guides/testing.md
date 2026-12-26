# Testing — bond-dr_no

Tests live under `tests/` and run offline with:

```bash
uv sync --extra dev
uv run pytest tests/ --cov=src --cov-fail-under=90
```

The suite is zero-mock, uses real data and computed numerics, and enforces the
90% line+branch coverage floor. It includes determinism checks for regenerated
artifacts, manuscript token cross-reference checks, and a suite-hygiene scan for
declared substitutions. `.github/workflows/ci.yml` runs the tests plus ruff,
format, mypy, vendored-provenance, version, and standard manuscript validation
steps. See [../testing_philosophy.md](../testing_philosophy.md) for the test
doctrine and [../verification.md](../verification.md) for exact commands.
