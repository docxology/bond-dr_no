# Overview

Dr. No: CRAB KEY — Special-Agent Mission Software is the PROJECT BOND film
package for *Dr. No* (1962), development version 2026.12.29, under the MIT License.
It implements deterministic radiation and isotope forensics: gamma-spectrum
isotope identification, energy calibration and Currie minimum detectable
activity, Bateman decay-chain projection, photon shielding, external and
inhaled dose assessment, Gaussian plume dispersion over Pasquill–Gifford
stability classes A–F, and Crab Key-style island threat assessment.

The mission scenario is declared in the `mission:` block of
`docs/manuscript/config.yaml` and loaded strictly by `src/dr_no/scenario.py`.
The domain modules under `src/dr_no/` are pure and configuration-independent;
`src/dr_no/canonical.py` performs the single metric pass that feeds both the
frozen BOND-API `MissionProvider` adapter (`src/dr_no/mission.py`) and the
token-driven mission report. The package declares its version consistently
across `pyproject.toml`, `src/dr_no/__init__.py`, `CITATION.cff`, and
`docs/manuscript/config.yaml`.
