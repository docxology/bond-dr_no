# Contributing to bond-dr_no

`bond-dr_no` is the PROJECT BOND film package for *Dr. No* (1962), mission
codename CRAB KEY, published at `https://github.com/docxology/bond-dr_no`.

1. Read [AGENTS.md](AGENTS.md), [docs/agent_instructions.md](docs/agent_instructions.md),
   and [docs/repository-standard.md](docs/repository-standard.md).
2. Create a focused branch from `main`.
3. Keep code, docs, manuscript sources, tests, and `CHANGELOG.md` in sync.
   Never hand-author a result in a numbered manuscript section; use the token
   hydrator and `docs/manuscript/config.yaml` as the source of truth.
4. Run the local gate and verification commands in
   [docs/verification.md](docs/verification.md):
   `uv run pytest tests/ --cov=src --cov-fail-under=90`, ruff check/format,
   mypy, `scripts/vendor.py --check`, and the standard manuscript render/check.
5. Open a pull request with problem, change, and validation evidence. Required
   CI checks must pass; do not bypass gates, force-push, move tags, or commit
   secrets.
