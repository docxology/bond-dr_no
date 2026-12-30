# Changelog

All notable changes to `bond-dr_no` (Dr. No — CRAB KEY) are documented here.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/) and
[calendar versioning](docs/guides/versioning-and-releases.md) for new development.

## [Unreleased]

### Changed

- `external_dose_rate` and `shielded_external_dose_rate` now default to Sv/s
  so their outputs can be combined and integrated directly. To retain the
  earlier reporting unit, pass `unit="mSv/h"`. The canonical probe retains mSv/h.

### Fixed

- The verification guide now cites the local API documentation check and
  identifies the separate fleet compliance check.

## [2026.12.29] (planned)

### Changed

- Align the development package, citation and manuscript on a calendar
  version. The vendored protocol keeps its independent version.
- Escape literal underscores in bibliography notes so PDF builds can use
  standard BibTeX.
- Restore the document linked by the vendored protocol README from the
  same upstream commit. Verify its checksum with the other copied files.

## [0.3.0] - 2026-12-26

### Added

- Docxology public-repository standard surfaces: `docs/` guides, verification
  record, API reference, release notes, and repository-standard declaration.
- Standard manuscript render contract (`scripts/render_manuscript.py`,
  `scripts/check_versioning.py`) with placeholder-free overview, verification,
  and references sections listed in `docs/manuscript/config.yaml`; the original
  numbered token-driven mission report and its hydrator are preserved.
- `CONTRIBUTING.md`, `compliance_profile.yaml`, `run.sh`, `docs/manuscript/figures/`,
  and `repository-code` in `CITATION.cff`.
