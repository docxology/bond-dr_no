# Standalone guide

`bond-dr_no` (Dr. No — CRAB KEY) is a self-contained BOND-suite film package with its own `vendor/bond-api` contract copy.

```bash
uv sync --extra dev
uv run pytest tests/ --cov=src --cov-fail-under=90
uv run python scripts/z_generate_manuscript_variables.py
```

See [docs/README.md](docs/README.md), [docs/manuscript/README.md](docs/manuscript/README.md), and [docs/package-maintenance.md](docs/package-maintenance.md) for verification and release details.
