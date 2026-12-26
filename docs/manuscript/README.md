# docs/manuscript/ — the CRAB KEY mission report

Numbered markdown sections compose the report; the sidecars configure and
document it.

| File | Role |
| --- | --- |
| `00_abstract.md` … `07_scope_and_related_work.md`, `99_references.md` | the rendered report, in order |
| `config.yaml` | paper metadata **and** the `mission:` scenario of record |
| `references.bib` | the bibliography — verified sources only |
| `preamble.md` | pandoc title block |
| `SYNTAX.md` | citation, cross-reference, and token conventions |
| `AGENTS.md` | the token protocol and editing rules |

## config.yaml does two jobs

It carries the usual paper metadata (title, authors, keywords, version) **and**
the `mission:` block that declares the entire computational scenario — detector,
source mixture, meteorology, facilities, probes, thresholds.

That block is the source of truth for the software, not just for the report:
`src/dr_no/scenario.py` loads and validates it, and `canonical.py`,
`figures/plots.py`, and `manuscript_variables.py` all read it. Editing a value
there moves the computation, the figures, and this report together.

## Render

Prerequisites: Python 3.11+ with `uv`; Pandoc 3.x and XeLaTeX for the PDF.

```bash
uv run python scripts/z_generate_manuscript_variables.py
```

Writes `output/data/manuscript_variables.json` (the token map) and
`output/manuscript/` (sections with tokens resolved). Strict by default: any
unresolved token fails. Pass `--allow-draft` to skip strict resolution while
drafting.

Figures are regenerated separately with
`uv run python scripts/run_mission.py render`.

## The one rule

Never hand-author a number in a numbered section. See `AGENTS.md`.

## Repository-standard manuscript contract

The numbered sections above remain the maintained token-driven mission report.
They intentionally contain `{{TOKEN}}` placeholders resolved from the scenario
by `scripts/z_generate_manuscript_variables.py` into the git-ignored
`output/manuscript/` directory; keep that token source and hydration workflow
intact.

Because the repository-standard render contract requires the files listed in
`config.yaml` → `files` to be placeholder-free, that list names three
placeholder-free standard sections kept alongside the numbered report:
`standard_overview.md`, `standard_verification.md`, and `standard_references.md`.
They summarize the repository, verification commands, and bibliography facts
without adding token placeholders. Run the standard render with:

```bash
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript --check
```

The deterministic manifest is `output/manuscript/render_manifest.json`. The
same split is declared in `compliance_profile.yaml` (`manuscript.files`,
`original_token_hydrated_sections`, `token_hydrator`).

## Sections

| File | Section |
| --- | --- |
| [00_abstract.md](00_abstract.md) | Abstract |
| [01_introduction.md](01_introduction.md) | Introduction |
| [02_methodology.md](02_methodology.md) | Methodology |
| [03_results.md](03_results.md) | Results |
| [04_conclusion.md](04_conclusion.md) | Conclusion |
| [05_experimental_setup.md](05_experimental_setup.md) | Experimental setup |
| [06_reproducibility.md](06_reproducibility.md) | Reproducibility |
| [07_scope_and_related_work.md](07_scope_and_related_work.md) | Scope and related work |
| [99_references.md](99_references.md) | References |
