# Verification

The repository gate is run offline from the repository root with `uv`:

```bash
uv sync --extra dev
uv run pytest tests/ --cov=src --cov-fail-under=90
uv run ruff check src/ scripts/ tests/
uv run ruff format --check src/ scripts/ tests/
uv run mypy src/ scripts/
uv run python scripts/vendor.py --check
```

The manuscript and repository-standard checks are:

```bash
uv run python scripts/run_mission.py render
uv run python scripts/z_generate_manuscript_variables.py
uv run python scripts/check_versioning.py
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript --check
```

These commands exercise the test suite with its coverage floor, the lint,
format, type, and vendored-provenance gates, token hydration for the original
numbered mission report, version consistency, and the deterministic offline
manuscript render manifest. Detailed commands and expected outcomes are
recorded in `docs/verification.md`.
