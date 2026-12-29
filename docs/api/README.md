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

## Dose rate units

`external_dose_rate`, `shielded_external_dose_rate` and
`dose_rate_from_concentration` return Sv/s by default. Pass these rates
directly to `combined_dose_rate`. The result is in Sv/s, and
`integrated_dose` multiplies by seconds to return Sv.

Earlier releases returned external rates in mSv/h. For that reporting unit,
pass `unit="mSv/h"` to either external helper. Remove any manual conversion
from mSv/h when composing the default results. The canonical
`external_dose_probe_msv_h` field still reports mSv/h.

## Interface

The package is a Python library and CLI (`scripts/run_mission.py`), not an HTTP
service. Its protocol adapter is exercised through the BOND-API `MissionProvider`
surface (`dr_no.mission.MissionProvider`) and the `CLI` phases
`brief`, `recon`, `plan`, `execute`, `debrief`, `full`, and `render`.
