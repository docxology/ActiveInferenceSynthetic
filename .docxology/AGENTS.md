# AGENTS.md — `.docxology/`

This folder is managed by the docxology Sidecar tool. Keep it plaintext and safe
to publish; do not place credentials, private project data, or sealed payloads here.

- `manifest.toml` holds the repository's Sidecar identity fields. Preserve the
  repository name and immutable repository ID; owner, ORCID, tags and license note
  remain empty unless the repository's public metadata supports them.
- `.sidecar-lock.toml` is the empty plain lock for this metadata-only profile.
  Update ciphertext and lock together when adding sealed files; never edit lock
  integrity hashes by hand.

Run the repository's normal verification commands after changing this folder.
Do not add project content to `.docxology`; it identifies the repository, not the
research record.
