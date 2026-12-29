# Python checks

[checks.yml](../../.github/workflows/checks.yml) configures Python checks for
`main` pushes, pull requests and manual dispatch. See GitHub for current hosted status and results.
[Workflow status](https://api.github.com/repos/docxology/ActiveInferenceSynthetic/actions/workflows/checks.yml) ·
[Run history](https://api.github.com/repos/docxology/ActiveInferenceSynthetic/actions/workflows/checks.yml/runs)

| Setting | Value |
| --- | --- |
| Python matrix | 3.11, 3.14 and 3.15.2; the package supports Python 3.11+ |
| uv | 0.14.0 |
| checkout | actions/checkout v7.0.1, pinned to its full commit |
| setup-uv | astral-sh/setup-uv v10.4.2, pinned to its full commit |
| cache | actions/cache v6.1.0, pinned to its full commit |
| Permissions | Repository contents read only |

The Python job installs the locked dev extra, runs Ruff/mypy, checks tracked
publication assets and folder/link consistency, runs pytest with the 90% source
coverage floor, builds the package, and exercises the installed wheel in an
isolated environment.

The `lean` job installs the pinned Lean 4 toolchain through the SHA-pinned elan
bootstrap, caches elan/Lake, fetches the Mathlib cache, runs `lake build`, runs
the axiom audit, and exercises both positive and false-proposition controls via
`tests/test_formal_lean.py`. Native proof tests still report explicit skips when
run locally without Lake; source-level formal contracts always run. A green
Python badge alone does not certify rendered paper, encoded video, hosted release
or physical interpretation.

Reproduce the Python checks with [CONTRIBUTING.md](../CONTRIBUTING.md).
For full proofs, use [formal setup](formal.md). Keep the action
versions and this inventory aligned. Edit requirements: [AGENTS.md](../../.github/workflows/AGENTS.md).

## Manuscript validation

[Manuscript validation](../../.github/workflows/manuscript-validation.yml)
runs `python scripts/check_manuscript.py` on Python 3.12 for pushes to
`main`, pull requests and manual runs. The job has read-only access to
repository contents and a ten-minute timeout. It pins actions/checkout v7.0.1
and actions/setup-python v7.1.0 to their full commit hashes.
