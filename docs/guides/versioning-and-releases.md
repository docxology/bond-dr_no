# Versioning and releases — bond-dr_no

`bond-dr_no` uses Semantic Versioning. The current version is `0.3.0`, and it
must agree across:

- `pyproject.toml` → `[project].version`
- `src/dr_no/__init__.py` → `__version__`
- `CITATION.cff` → `version`
- `docs/manuscript/config.yaml` → `paper.version` (gated by
  `tests/test_version_identity.py`)
- newest released heading in `CHANGELOG.md`

Check consistency with:

```bash
uv run python scripts/check_versioning.py
```

## Release checklist

1. Regenerate figures and token-hydrated manuscript sections; run the gates in
   [../verification.md](../verification.md).
2. Update `CHANGELOG.md` under a new released heading and add
   `docs/releases/v<version>.md` with validation evidence (current:
   [v0.3.0](../releases/v0.3.0.md)).
3. Tag and publish only with maintainer authorization. Never move or delete
   tags. No DOI or archival release has been minted for this package; do not
   invent one.
