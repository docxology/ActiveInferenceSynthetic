# Verification — ActiveInferenceSynthetic

Run these checks from a clean checkout:

```bash
uv sync --locked --extra dev
uv run pytest tests/ --cov=src --cov-fail-under=90
uv run python scripts/verify_publication.py
uv run python scripts/check_manuscript.py
```

| Surface | Verified by |
| --- | --- |
| Tests | Follow the [contributor checks](CONTRIBUTING.md) and report native Lean skips separately. |
| Manuscript sources | files listed in `docs/manuscript/config.yaml` exist, are non-empty, and contain no unresolved placeholders |
| Documentation | `docs/` pages and local links resolve |
| Versioning | `uv run pytest tests/test_publication.py -q` checks the calendar version, editable lock and archived citation against `publication.json`. |

## Expected results

Tests pass and the repository satisfies the required checks of
`docs/repository-standard.md`. Record exact command output when changing
results, figures, or manuscript claims.
