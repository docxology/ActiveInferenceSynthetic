# Versioning and releases

The planned development version is **2026.12.30**. Cite the commit when
using development code. For the published paper, cite
[distribution 0.6.1](https://doi.org/10.5281/zenodo.23396307). That
distribution contains the 0.5.0 scientific package and manuscript, with
the lecture from teaching release 0.6.0.

## Prepare a revision

Use a real date in `YYYY.MM.DD` format. Add a positive numeric suffix
such as `.1` for a second revision on the same day. Match the planned
heading in the [changelog](../../CHANGELOG.md) to the package metadata,
package constants, manuscript config, citation, CodeMeta and Zenodo metadata.
Keep `date-released` and a new version DOI out of development metadata.
The citation's `preferred-citation` continues to identify the published paper.

Refresh the editable entry in `uv.lock` and review the dependency pins.
Python normalizes leading zeros in version components. Run the
[verification checks](../verification.md) and the
[manuscript workflow](../rendering_pipeline.md) for a new source edition.

## Release

Follow the [publication guide](../publication.md). For an approved release,
replace the planned heading with a dated entry and add a release note under
`docs/releases/`. Update the citation, deposit and manuscript publication
status together. Preserve existing tags, DOIs, artifact hashes and receipts.
Only tag or publish with maintainer authorization.
