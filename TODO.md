# TODO — dr_no (CRAB KEY)

This file tracks only work that is still open. Implemented behavior is described
in [`README.md`](README.md) and [`docs/architecture.md`](docs/architecture.md);
measured verification results live in
[`docs/_generated/COUNTS.md`](docs/_generated/COUNTS.md).

## Verified state

Re-measured on 2026-12-24 after the round-2 remediation:

- **380 tests passed, 0 failed, 0 skipped**
- `src/` line + branch coverage: **100.00%** (gate floor 90%)
- Ruff check, Ruff format check, and mypy: clean
- `scripts/vendor.py --check`: clean
- Manuscript regeneration: byte-identical across repeated runs in the same
  environment
- No template-scaffold lineage and no mock framework

## Open work

### Verification

- **V2 — External provenance for the Pasquill–Gifford reference values.** The
  published-value tests currently keep their reference values in
  `tests/test_plume_model.py`; move them to a citable data file under `data/`
  with page-level source attribution.
- **V4 — Cross-film chain binding.** No package-local test drives `dr_no.recon`
  with a foreign-format goal from another film; the harness lives outside this
  repository.
- **D1 residual — In-suite COUNTS equality check.** `scripts/z_generate_counts.py`
  regenerates the live counts from a real run, but the suite deliberately does
  not rerun itself inside itself to compare the committed file.

### Documentation

- **D2 — Per-row dose-constant provenance.** Inhalation dose coefficients and
  specific gamma constants are cited as blocks rather than per table row; make
  each value independently auditable.

### Extensions

- **E1 — Compton continuum in the detector model.** Replace the flat continuum
  with a Klein–Nishina-derived shape and retune SNR tests.
- **E2 — Escape peaks and coincidence summing.** Model escape peaks above
  1.022 MeV and cascade summing; currently disclosed as a scope limit.
- **E3 — Deposition and depletion in the plume.** Add a dry/wet depletion term
  and bind it with a mass-conservation test.
- **E4 — Provenance persistence through `bond-utilities`.** Adopt
  `record_provenance_outcome` while preserving deterministic timestamps and
  the scenario fingerprint delegation.

## Known limitations (accepted)

- **L1.** `sigma_z` beyond 1 km is an extrapolation using Martin's near-field
  coefficients; the separate far-field branch is not implemented.
- **L2.** Dispersion coefficients are floored at 0.1 m near the source, so the
  immediate near-source region is not quantitatively modelled.
- **L3.** The Pasquill–Gifford tests validate arithmetic, units, and coefficient
  transcription; they do not independently validate Martin's original fit.
- **L4.** Threat banding is a scenario-declared decision rule, not a regulatory
  standard.
- **L5.** Physical constants are representative literature values at coarse
  tabulation and are screening-grade, not a licensed consequence assessment.
- **L6.** Upstream repository:
  `https://github.com/docxology/bond-dr_no`, default branch `main`.

## Standing constraints

- Never change the public shape of `mission.py` or `GADGETS`.
- Never reintroduce template-scaffold lineage strings.
- Never introduce a mock framework or non-deterministic persisted data.
- Never derive a token, metric, or provenance field from the wall clock.
- Never hand-author a metric in manuscript prose.
- Never let a failure path return a plausible-looking number.

## Verification gate

```bash
uv run pytest tests/ --cov=src --cov-fail-under=90
uv run ruff check src/ scripts/ tests/
uv run ruff format --check src/ scripts/ tests/
uv run mypy src/ scripts/
uv run python scripts/vendor.py --check
uv run python scripts/run_mission.py render
uv run python scripts/z_generate_manuscript_variables.py
uv run python scripts/z_generate_counts.py
```
