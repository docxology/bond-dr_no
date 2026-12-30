# Verification — bond-dr_no

Run these checks from a clean checkout at the commit under review. `uv` is the
recorded dependency manager; `bond-api` resolves from the vendored copy in
`vendor/bond-api`.

```bash
uv sync --extra dev
uv run pytest tests/ --cov=src --cov-fail-under=90
uv run ruff check src/ scripts/ tests/
uv run ruff format --check src/ scripts/ tests/
uv run mypy src/ scripts/
uv run python scripts/vendor.py --check
uv run python scripts/check_versioning.py
test -s docs/api/index.md && test -s docs/api/README.md
uv run python scripts/run_mission.py render
uv run python scripts/z_generate_manuscript_variables.py
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript --check
```

| Surface | Verified by | Expected outcome |
| --- | --- | --- |
| Tests and coverage | `uv run pytest tests/ --cov=src --cov-fail-under=90` | All tests pass; line+branch coverage on `src/` meets the 90% floor; no mock framework is used; determinism tests pass |
| Lint, format, types | `uv run ruff check`, `uv run ruff format --check`, `uv run mypy` | No findings |
| Vendored provenance | `uv run python scripts/vendor.py --check` | `vendor/bond-api` bytes match the recorded provenance |
| Version consistency | `uv run python scripts/check_versioning.py` | `pyproject.toml`, `src/dr_no/__init__.py`, `CITATION.cff`, and newest `CHANGELOG.md` heading all report the same development version |
| Mission artifacts | `uv run python scripts/run_mission.py render`, `scripts/z_generate_manuscript_variables.py` | Three figures under `output/figures/`; token map and hydrated numbered sections under `output/` |
| Original token manuscript | `scripts/z_generate_manuscript_variables.py` and `tests/test_manuscript_variables.py` | Every `{{TOKEN}}` in numbered sections resolves; no leftover placeholders; links resolve |
| Standard manuscript contract | `scripts/render_manuscript.py` render and `--check` | The three `files` entries in `docs/manuscript/config.yaml` exist, are non-empty, contain no placeholders, and match the SHA-256 `output/manuscript/render_manifest.json` |
| API documentation | `test -s docs/api/index.md && test -s docs/api/README.md` from [the compliance profile](../compliance_profile.yaml) | Both files exist and are non-empty |
| Verification guide | `tests/test_scripts_smoke.py::test_verification_guide_paths` in the test suite | Python files named in this guide exist in the checkout |

The fleet-wide compliance check described in the [repository standard](repository-standard.md)
requires separate tooling. The local commands above cover the listed checks only.

## Notes on the two manuscript surfaces

The original numbered mission report (`00_abstract.md` through
`99_references.md`) is token-driven and preserved as maintained source; it is
hydrated by `scripts/z_generate_manuscript_variables.py` into
`output/manuscript/`. The repository-standard `files` list in
`docs/manuscript/config.yaml` points to the placeholder-free
`standard_overview.md`, `standard_verification.md`, and `standard_references.md`
sections so the deterministic offline render contract validates without
touching the token sources. Both surfaces are documented in
`docs/manuscript/README.md` and `compliance_profile.yaml`.
