# Manuscript rendering

Manuscript sources live in `docs/manuscript/`:

- `config.yaml` — paper metadata (`paper.title`, `paper.version`, `authors`, `files`)
- `references.bib` — bibliography
- sections listed in `files`
- `figures/` — figure assets or registry

Validate that every listed section exists, is non-empty, and has no unresolved
placeholders (`{{token}}` or `<<TOKEN>>`). For a clean-checkout render, generate
the figures first and enforce the prerequisite before rendering:

```bash
uv run python scripts/generate_all_figures.py
uv run python scripts/check_manuscript.py --require-figures
```

`--require-figures` fails with the missing path and generation command when a
section references an absent generated PNG. Without generated output, the
default check reports the same prerequisite as informational source-only
validation. Render the manuscript offline to Markdown/HTML (and PDF when Pandoc
and XeLaTeX are available), describing the rendered outputs with SHA-256
digests in a deterministic manifest.
