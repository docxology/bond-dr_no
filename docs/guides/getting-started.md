# Setup and quickstart — bond-dr_no

Follow the existing setup in [README.md](../../README.md) and
[../package-maintenance.md](../package-maintenance.md). From the repository
root:

```bash
uv sync --extra dev
uv run pytest tests/ --cov=src --cov-fail-under=90
uv run python scripts/run_mission.py full
```

Generate the manuscript artifacts:

```bash
uv run python scripts/run_mission.py render
uv run python scripts/z_generate_manuscript_variables.py
```

See [../verification.md](../verification.md) for every gate command and what it
proves, and [../repository-standard.md](../repository-standard.md) for the
repository contract.
