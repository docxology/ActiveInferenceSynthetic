# Numerical and tooling interfaces

Import the installed package as `active_inference_synthetic`. Repository
scripts use the checkout's `src` package. The package root
[export list](../../src/__init__.py) and the modules below define the maintained
Python interfaces. The [quick start](../quickstart.md) covers the locked setup.

| Area and implementation | Package-root exports | Input and result contract |
| --- | --- | --- |
| [Categorical perception](../../src/generative_model.py) | `joint`, `evidence`, `surprise`, `posterior`, `variational_free_energy`, `vfe_components`, `minimize_free_energy`, `BeliefDescent` | Pass an observations-by-states likelihood, a prior with one entry per state, and an observation index. Belief-consuming operations also take a distribution over those states. Descent returns the belief and free-energy histories. |
| [One-step policy scoring](../../src/expected_free_energy.py) | `predicted_outcomes`, `predicted_posteriors`, `pragmatic_value`, `epistemic_value`, `expected_free_energy`, `select_policy`, `PolicySelection` | Pass outcomes-by-states matrices and a common state belief. Policy selection takes a nonempty list of action models with matching shapes and strictly positive outcome preferences. It returns the selected index and the per-action score and value arrays. |
| [Decision value](../../src/value_of_information.py) | `value_of_information`, `DecisionValue` | Pass an observations-by-states channel, state prior, finite actions-by-states utility matrix and finite nonnegative cost. The result gives baseline, informed, gross and net values, information gain, and feedback actions. Unreachable observations have no action. |
| [Isotropic OU model](../../src/ou_model.py) and [flow](../../src/free_energy_flow.py) | `IsotropicOU`, `free_energy`, `grad_free_energy`, `flow_field`, `solenoidal_is_conservative` | Work with the two-dimensional isotropic model. The model parameters must be finite, precision positive, and deterministic-flow dissipation nonnegative. |
| [Deterministic trajectories](../../src/trajectories.py) | `integrate_trajectory`, `free_energy_along`, `net_rotation` | Fixed-step RK4 takes a two-coordinate start and positive step size and count. The path is shaped `(steps + 1, 2)` and starts with the supplied position. Rotation is measured in radians. |
| [Gaussian blanket](../../src/markov_blanket.py) | `covariance_from_precision`, `conditional_covariance`, `partial_correlation`, `correlation_matrix`, `is_markov_blanket` | Use the covariance or precision explicitly requested by each operation. Blanket testing uses the internal–external precision block and the supplied tolerance. The module validates matrix and index prerequisites. |
| [Stationary diffusion](../../src/steady_state.py) | `drift_matrix`, `stationary_covariance`, `probability_current`, `entropy_production_rate`, `current_circulation` | Stationary and diffusion quantities require positive dissipation. The current returns two components at the requested coordinates. Use the [methods guide](../methods.md) for units and interpretation bounds. |

Categorical likelihood and channel columns sum to one. State priors and
beliefs are one-dimensional distributions. The [shared probability
validators](../../src/_prob.py) specify floating-point tolerances. The module
references define which inadmissible inputs raise `ValueError` and how
zero-probability cases are handled. See the owning modules before mixing
state, action, outcome and coordinate axes.

## Module-level entry points

- [Multi-step planning](../../src/policy_planning.py) exposes
  `enumerate_policies`, `evaluate_policy` and `select_multistep_policy`
  with `PolicyEvaluation` and `MultiStepSelection`. Exhaustive enumeration is
  bounded by a default branch-evaluation cap that raises `ValueError` before
  large allocations; pass a larger cap or `None` to opt out. The
  [history bridge](../../src/planning_bridge.py) exposes `HistoryEFE`
  and `two_step_history_efe`.
- [Closed-loop examples](../../src/synthetic_agent.py) and the
  [hierarchical model](../../src/hierarchical_model.py) expose the
  module-local `synthetic_agent_demo`, `run_agent`,
  `hierarchical_demo` and `infer_hierarchy` interfaces.
- [Output paths](../../src/project_paths.py) and [manuscript variables](../../src/manuscript_variables.py)
  support the project scripts. Figure rendering, teaching experiments and
  manuscript hydration write disposable outputs as described in the
  [script guide](../developer/scripts.md) and the
  [pinned rendering recipe](../rendering_pipeline.md).

## Separate tooling contracts

The numerical package and file-oriented scripts form the project interfaces.
[Lean verification](../developer/formal.md) and [GNN specifications and
validation](../gnn_specifications.md) have separate inputs and runtimes.
The [standalone guide](../STANDALONE.md) describes their dependency boundary
and the external Template renderer.
