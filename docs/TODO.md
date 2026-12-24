# Completed Synthetic improvement scope

Owner: Daniel Ari Friedman. This revision implements the bounded development
scope described in [ISA.md](ISA.md), with scientific evidence kept separate from
publication or biological adequacy claims.

- **Closed-loop agent:** an informative cue changes the next commitment;
  a matched uninformative cue leaves the posterior and tie rule unchanged.
- **Hierarchy:** exact context-state-observation prediction and joint conditioning,
  with both hidden marginals and real malformed/impossible-evidence controls.
- **Thermodynamic/informational teaching:** a dedicated interpretation section
  distinguishes VFE, EFE, physical units, drift, density, current, and assumptions.
- **Gaussian bridge:** an additional matched native four-axis carrier reuses the
  upstream Gaussian conditional-independence theorem and a coupled endpoint control.
  The original numerical precision fixture remains separately qualified.
- **Planning bridge:** a normalized two-step Boolean history channel proves the
  terminal objective's constant offset and exposes cumulative-scoring differences.
- **Paper and lecture:** the revised paper and measured twenty-minute lecture
  are distributed at the repository root and through the
  [public release](https://github.com/docxology/ActiveInferenceSynthetic/releases/tag/synthetic-public-v0.6.1).
  [Publication](publication.md) and [lecture](lecture.md) guides record
  the archival boundary and frozen replay inputs.

The selected additions are implemented. General learned models, arbitrary feedback
control, empirical intelligence, or a universal physical equivalence are outside
this paper's claims, rather than implied by its demonstrations. A future expansion
must name its own model and acceptance tests.

## Workflowz review — 2026-11-10

- [x] **AIS-01 — Enforce absolute probability and precision symmetry tolerances.**
  - Likelihood column sums use `atol=1e-8` and precision symmetry uses
    `atol=1e-10`, both with `rtol=0.0`.
  - Regression tests reject a column sum of `1.000005` and an off-diagonal
    difference of `25` at matrix scale `2e8`. They accept a sum of `1.000000005`
    and a symmetric positive-definite matrix at the same scale.
  - Run `uv run pytest tests/test_prob.py tests/test_markov_blanket.py tests/test_generative_model.py tests/test_expected_free_energy.py -q`.

- [x] **AIS-02 — Rebind live formal documentation and citations.** The
  [formal setup](developer/formal.md), [positioning guide](positioning.md),
  [manuscript](manuscript/README.md) and citation metadata record the pins in
  `formal/lake-manifest.json` and `formal/lean-toolchain`. The chapter claims
  retain their existing mathematical hypotheses.

- [x] **AIS-03 · P1 — Align Python support, lint target, and CI inventory with executable metadata.**
  - **Evidence:** `pyproject.toml:25` and `uv.lock` require Python `>=3.11`; Ruff targets `py311` (`pyproject.toml:87`). The CI matrix runs Python 3.11, 3.14 and 3.15.2 with uv 0.14.0 and setup-uv v10.4.2, and the reader, workflow and testing guides describe the same versions.
  - **Outcome:** The package floor is consistently documented as Python 3.11+, Ruff targets `py311`, and `tests/test_runtime_metadata.py` compares `requires-python`, Ruff's target, the parsed CI matrix/action versions and their documentation. The GitHub homepage remains an exact rebased copy of the root README.
  - **Probe:** Run `uv run pytest tests/test_runtime_metadata.py tests/test_publication.py -q && uv run ruff check src scripts tests`; metadata checks, README-drift/link checks and lint pass.
  - **Dependencies/constraints:** Do not lower `requires-python` or rewrite archived release history. Update only the current Unreleased notes and live guides.

- [x] **AIS-04 · P2 — Pin the default and latest CI interpreter to Python 3.15.2.**
  - **Evidence:** `.python-version` and the latest CI matrix entry both select CPython `3.15.2` (`.github/workflows/checks.yml`), while the 3.14 compatibility job and the 3.11 supported floor remain in the matrix.
  - **Outcome:** The checkout default and latest CI entry select exactly CPython `3.15.2`; current runtime documentation names the exact entry.
  - **Probe:** Run `uv sync --locked --extra dev --python 3.15.2 && uv run --frozen --no-sync python -c "import sys; assert sys.version_info[:3] == (3, 15, 2); print(sys.version)" && uv run --frozen --no-sync pytest tests/test_runtime_metadata.py -q`; synchronization preserves the lock, the interpreter assertion prints 3.15.2, and metadata checks pass.
  - **Dependencies/constraints:** This is an interpreter reproducibility pin, not a dependency upgrade: do not regenerate `uv.lock` or raise the package minimum solely for this change.

- [x] **AIS-05 — Reject Boolean observation indices in the generative-model core.**
  - Built-in Boolean values previously selected observations 0 and 1. NumPy
    Boolean values already raised `ValueError`. The shared observation guard now
    rejects both types consistently across the seven public functions.
  - The focused regressions exercise both Boolean values for each type and
    check exact Bayesian results for Python, signed NumPy, and unsigned NumPy
    integer indices.
