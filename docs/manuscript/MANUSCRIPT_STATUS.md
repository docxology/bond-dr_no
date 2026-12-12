# Manuscript Status

- **Project:** bond-dr_no
- **Manuscript title:** Dr. No: CRAB KEY — Special-Agent Mission Software
- **Location:** `docs/manuscript/` (canonical source). `output/manuscript/` holds token-resolved copies produced by `scripts/z_generate_manuscript_variables.py`; it is generated, never edited by hand.
- **Type:** Maintained film-package manuscript (9 section files: `00_abstract.md` … `07_scope_and_related_work.md`, `99_references.md`), plus `config.yaml`, `preamble.md`, `references.bib` and the `AGENTS.md` / `SYNTAX.md` sidecars.
- **Status file purpose:** Tracks publication-readiness of the content in this directory. The numbered sections are the maintained source; every metric in them is a `{{TOKEN}}` hydrated from `config.yaml` (which is also the mission scenario of record) and `src/dr_no/manuscript_variables.py`, so no result is hand-authored.
- **Current revision:** `HEAD 04575022d6e1a2e8fd03f97b2937560302d6a626` (`git rev-parse HEAD` when this file was written).
- **Publication decision / evidence boundary:** `config.yaml` records the repository (`https://github.com/docxology/bond-dr_no`) and states that it carries no DOI yet because no archival release has been minted for the package. No venue or DOI is claimed here beyond that statement.
