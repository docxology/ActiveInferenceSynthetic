# ActiveInferenceSynthetic

Public educational paper, numerical demonstrations, formal adapters, and narrated
lecture. Read [README.md](README.md) for the reader workflow and
[docs/positioning.md](docs/positioning.md) before changing mathematical scope.

## Ownership and sources

- `src/`: deterministic numerical cores; `src/figures/`: presentation only.
  Core mathematics belongs outside scripts and never imports template infrastructure.
- `scripts/`: figure, hydration, experiment, and optional GNN entry points.
  Publication verification checks files and documentation rather than scientific models.
- `formal/`: paper adapters over pinned upstream `FepSketches`; generic proofs
  belong in `fep_formal`. Preserve carriers, hypotheses, and complete axiom checks.
- `docs/manuscript/`: authored paper sections and render metadata.
- `data/`: claim ledger and authored GNN inputs.
- `media/`: frozen lecture edition and companions. Read its nested guides before editing.
- `output/`: generated working outputs; preserve existing evidence until replacement
  validation succeeds. Root PDF/video are deliberate versioned publication copies.

[CONTRIBUTING.md](docs/CONTRIBUTING.md) owns contributor setup and acceptance.
Read [.github/AGENTS.md](.github/AGENTS.md) before changing automation.
Update [CHANGELOG.md](docs/CHANGELOG.md) for repository-level changes; keep Unreleased
work distinct from immutable release snapshots and their existing receipts.

Working instructions remain in each folder's `AGENTS.md`. Reader guides
are indexed under [docs](docs/README.md). The figure registry in
`src/figures/render_all.py` and the authored YAML registry must agree.

## Verification

Run from the repository root:

```bash
uv sync --locked --extra dev
uv run pytest tests/ --cov=src --cov-fail-under=90
uv run python scripts/generate_all_figures.py
uv run python scripts/run_teaching_experiments.py
uv run python scripts/verify_publication.py
```

The full suite includes real Lean builds and false-proposition controls when
Lake is present. Report missing-tool skips explicitly; they do not verify proofs.
Formal setup is in the [formal developer guide](docs/developer/formal.md).
Use real files, numerical references, and subprocesses; mocking frameworks are prohibited.
The locked dev extra supplies lint/type tools and YAML stubs:
`uv run ruff check src scripts tests` and `uv run mypy src`.
Ruff is pinned to the original template's 0.15.21 toolchain; advancing the
linter is an explicit maintenance change rather than a silent default-rule change.

For source work, bind the Python environment, interpreter, temporary directory, uv
cache, and matplotlib cache to approved workspace storage. Verify resolved `sys.prefix`
and `sys.base_prefix` before Python source work; retain the existing environment
and dirty files when creating an isolated verification environment.

## Publication

[docs/publication.md](docs/publication.md) owns release/version distinctions and
the upload procedure. `publication.json` binds the root deliverables to their
hashes and archived lecture edition. `SHA256SUMS.txt` is the human-readable copy.
Verify both before upload; download published assets anonymously and compare hashes.
Create a successor Zenodo version while retaining earlier published records.

The tracked Python workflow defines numerical, source-contract, publication, lint,
type and packaging checks. Native Lean checks and rendered-media verification
remain separate; preserve explicit skip reporting.

Use the [development version policy](docs/guides/versioning-and-releases.md)
for new source revisions. Distribution `0.6.1` preserves scientific package and
manuscript `0.5.0` and lecture `edition_v15`. Keep its tags, DOIs and receipts intact.
Never commit secrets, force-push, move tags, bypass failing checks or hand-edit
published or generated artifacts. Regenerate outputs from their sources.
