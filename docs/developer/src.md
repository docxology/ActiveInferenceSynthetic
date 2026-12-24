# `src/` — README

Numerical cores and figure builders for the Active Inference overview. Numerical manuscript values and figures derive from these models. Lean
statements have their own upstream carriers and hypotheses; Python outputs do
not prove their correspondence.

## Quick start

```python
from src import minimize_free_energy, posterior
from src.demos import BELIEF_OBS, LIKELIHOOD, PRIOR

descent = minimize_free_energy(LIKELIHOOD, PRIOR, BELIEF_OBS)
descent.beliefs[-1]        # converged belief — equals posterior(...)
descent.free_energy[-1]    # the surprise it bounds, at the posterior
```

```bash
uv run pytest tests/ --cov=src --cov-fail-under=90   # from the project root
```

## Key features

- **Deterministic.** No RNG anywhere in the cores; every demonstration is
  reproducible for the same inputs and runtime. Floating-point and rendered
  binary identity across different dependency versions is not promised.
- **Single source of numbers.** `demos.py` holds the shared parameters that the
  figures, the tests, and the manuscript `{{TOKEN}}` values all consume.
- **Typed results.** Multi-field returns are frozen dataclasses
  (`BeliefDescent`, `PolicySelection`, `MultiStepSelection`, `PolicyEvaluation`).
- **No infrastructure coupling.** `src/` never imports the template
  `infrastructure` package. Only one script touches it:
  `scripts/00_preflight.py` (required). Manuscript hydration is project-owned
  (`src.manuscript_variables.hydrate_manuscript`) and both checkout modes use it.

## Modules

| Module | Role |
| --- | --- |
| `_prob.py` | Probability-vector validation and KL divergence |
| `ou_model.py` | `IsotropicOU` — `precision`, `gamma`, `omega` |
| `demos.py` | Shared demonstration parameters |
| `free_energy_flow.py` | Gaussian free energy, gradient, Helmholtz flow field |
| `generative_model.py` | Discrete generative model, VFE, `BeliefDescent` |
| `trajectories.py` | RK4 integration, net rotation |
| `expected_free_energy.py` | One-step EFE, pragmatic/epistemic value, `PolicySelection` |
| `policy_planning.py` | Multi-step policies, `MultiStepSelection` |
| `markov_blanket.py` | Gaussian blanket, partial correlation |
| `steady_state.py` | NESS current, entropy-production rate |
| `synthetic_agent.py` | Observation-sensitive cue and commitment episode |
| `hierarchical_model.py` | Exact two-level categorical prediction and inference |
| `planning_bridge.py` | Normalized history-channel EFE correspondence |
| `value_of_information.py` | Feedback utility, cost, and information |
| `experiment_suite.py` | Source-bound reports and negative controls |
| `project_paths.py` | `project_output_dirs()` |
| `manuscript_variables.py` | Live `{{TOKEN}}` map and manuscript hydration |
| [`figures/`](src_figures.md) | Matplotlib builders for all registered figures |

The package-level public API is whatever [`__init__.py`](../../src/__init__.py)
re-exports; `policy_planning`, `project_paths`, and `manuscript_variables` are
imported from their own modules.

## More information

- [AGENTS.md](../../src/AGENTS.md) — module contracts and the full export surface
- [STYLE.md](source_style.md) — source conventions
- [`figures/AGENTS.md`](../../src/figures/AGENTS.md) — the figure builder contract

Additional teaching cores: `synthetic_agent.py` (observation-sensitive commitment),
`hierarchical_model.py` (exact two-level inference), and `planning_bridge.py`
(normalized history carrier). Canonical native Gaussian fixture arrays live in
`demos.py` alongside the original numerical blanket fixture.
