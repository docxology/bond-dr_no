# Versioning and releases — bond-dr_no

`bond-dr_no` uses calendar versions (YYYY.M.D) for new development.
The development version must agree across these files.

- `pyproject.toml` → `[project].version`
- `src/dr_no/__init__.py` → `__version__`
- `CITATION.cff` → `version`
- `docs/manuscript/config.yaml` → `paper.version` (gated by
  `tests/test_version_identity.py`)
- newest versioned heading in `CHANGELOG.md`

The source citation for 0.3.0 records 2026-08-04. The
[repository standard update](../releases/v0.3.0.md) on 2026-12-26
retained that version. Cite development checkouts by exact commit and leave
the independent vendored protocol version unchanged.

Run the consistency check from the repository root.

```bash
uv run python scripts/check_versioning.py
```

## Release checklist

1. Regenerate figures and token-hydrated manuscript sections; run the gates in
   [../verification.md](../verification.md).
2. Update `CHANGELOG.md` with the release date and add
   `docs/releases/v<version>.md` with validation evidence.
3. Tag and publish only with maintainer authorization. Never move or delete
   tags. No DOI or archival release has been minted for this package; do not
   invent one.
