# Manuscript rendering — bond-dr_no

`docs/manuscript/` contains two cooperating surfaces:

1. **The original token-driven mission report** — numbered sections
   `00_abstract.md` through `99_references.md`, hydrated from the scenario by
   `scripts/z_generate_manuscript_variables.py` into
   `output/manuscript/`. Its tokens are `{{TOKEN}}` placeholders resolved from
   `docs/manuscript/config.yaml` and the canonical metric pass; never
   hand-author a number in those sections. `docs/manuscript/SYNTAX.md` and
   `docs/manuscript/AGENTS.md` define the token and formalism protocol.
2. **The repository-standard manuscript files** — `standard_overview.md`,
   `standard_verification.md`, and `standard_references.md`, listed in
   `docs/manuscript/config.yaml` → `files`. These are placeholder-free and
   validated/rendered by `scripts/render_manuscript.py`.

Run the original token hydrator and standard render contract:

```bash
uv run python scripts/z_generate_manuscript_variables.py
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript
uv run python scripts/render_manuscript.py --root . --formats md,html --output-dir output/manuscript --check
```

`render_manuscript.py` validates that every `files` entry exists, is non-empty,
stays inside `docs/manuscript/`, and has no unresolved placeholders, then writes
Markdown/HTML and the SHA-256 `render_manifest.json` under the ignored
`output/manuscript/`. `--check` verifies sources and outputs match the manifest.
The token-hydrated numbered report and figures are generated output and never
hand-edited; the binding PDF recipe in `docs/manuscript/README.md` remains the
publication path.
