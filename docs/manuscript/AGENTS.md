# `docs/manuscript/` technical contract

## Sources

| File | Role |
| --- | --- |
| `00_`–`99_*.md` | Authored sections; the numeric prefix is the render order |
| `config.yaml` | Title, subtitle, version, date, authors, keywords, render formats, test gates |
| `figure_registry.yaml` | Per-figure `id`, `file`, `section`, `caption`, `alt_text`, `builder`, `script` |
| `references.bib` | BibTeX citation records cited as `[@key]` |
| `preamble.md` | LaTeX declarations injected by Template's [combined PDF preamble step](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/infrastructure/rendering/_pdf_combined_preamble.py#L23-L38) |
| `MANUSCRIPT_STATUS.md` | Publication-readiness status of this directory |
| `SYNTAX.md` | Label, citation, and `{{TOKEN}}` syntax for authors |
| `AGENTS.md` / `README.md` | This contract / the section index |

Template reads the hydrated `config.yaml` for [render format selection](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/infrastructure/rendering/_manuscript_source.py#L290-L306)
and [PDF title-page metadata](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/infrastructure/rendering/_pdf_title_page_config.py#L84-L98).
The [publication metadata reader](https://github.com/docxology/template/blob/87704feae0a4490ef7dad9c931d268e8c30273c2/infrastructure/publishing/metadata/metadata_from_config.py#L248-L271)
accepts the authored YAML. Keep `paper.version` aligned with the package version
in [`pyproject.toml`](../../pyproject.toml).

`figure_registry.yaml` must stay in sync with `src/figures/render_all.py`
(the authoritative renderer map), the `expected_figures` list in
`experiment_plan.yaml`, the `figure_types` / `artifact_expectations` lists in
`domain_profile.yaml`, and the `{#fig:...}` anchors in the numbered sections.

## Figure references resolve at render time

Numbered sections reference PNGs at `../../output/figures/` from this
directory. The hydrator rewrites those paths to `../figures/` in
`output/manuscript/`. Author paths against this canonical source tree.

## Claim bindings

- Flow and trajectories: `src/free_energy_flow.py`, `src/trajectories.py`
- Perception/VFE: `src/generative_model.py`
- Expected free energy: `src/expected_free_energy.py`
- Blanket: `src/markov_blanket.py`
- NESS current: `src/steady_state.py`
- Closed-loop/hierarchy: `src/synthetic_agent.py`, `src/hierarchical_model.py`
- Decision value: `src/value_of_information.py`, `src/experiment_suite.py`
- History planning: `src/policy_planning.py`, `src/planning_bridge.py`
- Finite path thermodynamics: `formal/ActiveInferenceFormal/Thermodynamics.lean`
- Formal statements: `formal/ActiveInferenceFormal/`

Numeric claims in numbered sections are `{{TOKEN}}` values from
`src/manuscript_variables.py::generate_variables()`. Never hard-code a demo
number in authored prose. Hydrate with:

```bash
uv run python scripts/z_generate_manuscript_variables.py
```

Regenerate figures and rerun the relevant tests after changing a numerical
claim, caption, or demonstration parameter. Follow [the rendering guide](../rendering_pipeline.md)
to prepare the physical working checkout and run Stages 03 and 04 from the
Template root.
