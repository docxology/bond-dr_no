# API reference — bond-dr_no (`dr_no`)

This directory documents the public Python API of `dr_no`, the CRAB KEY
package under `src/dr_no/`. The reference is organized by module layer:

- [index.md](index.md) — module, class, function, and CLI/protocol index with
  the public names exported by `dr_no` and its submodules.
- The module docstrings and type annotations in `src/dr_no/` are the source of
  truth; `PYTHONPATH=src python -c "import dr_no; print(sorted(dr_no.__all__))"`
  lists the top-level exports.
- `docs/architecture.md` describes module composition and the dependency
  direction; `docs/manuscript/SYNTAX.md` documents the token/formalism surface.

The package is a Python library and CLI (`scripts/run_mission.py`), not an HTTP
service. Its protocol adapter is exercised through the BOND-API `MissionProvider`
surface (`dr_no.mission.MissionProvider`) and the `CLI` phases
`brief`, `recon`, `plan`, `execute`, `debrief`, `full`, and `render`.
