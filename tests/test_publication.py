from __future__ import annotations

import hashlib
import json
import re
import tomllib
from datetime import date
from pathlib import Path

import pytest
import yaml

from scripts.verify_publication import verify
from src import __version__, figures


def fixture_tree(root: Path) -> list[str]:
    assets = {}
    for name, content in {
        "ActiveInferenceSynthetic_Revised.pdf": b"%PDF-1.7 fixture",
        "ActiveInferenceSynthetic_20min.mp4": b"ftyp fixture",
    }.items():
        (root / name).write_bytes(content)
        assets[name] = {"bytes": len(content), "sha256": hashlib.sha256(content).hexdigest()}
    (root / "publication.json").write_text(json.dumps({"schema_version": 1, "assets": assets}))
    (root / "SHA256SUMS.txt").write_text(
        "".join(f"{entry['sha256']}  {name}\n" for name, entry in assets.items())
    )
    (root / "README.md").write_text("# Fixture\n[paper](ActiveInferenceSynthetic_Revised.pdf)\n")
    (root / "AGENTS.md").write_text("# Fixture instructions\n")
    return sorted(path.name for path in root.iterdir())


def test_valid_files_and_local_links(tmp_path: Path) -> None:
    paths = fixture_tree(tmp_path)
    result = verify(tmp_path, paths)
    assert result["assets"] == 2
    assert result["maintained_folders"] == 1
    assert result["local_link_paths"] == 1


@pytest.mark.parametrize("content", [b"truncated", b"%PDF-1.7 corrupt"])
def test_corrupt_asset_is_rejected(tmp_path: Path, content: bytes) -> None:
    paths = fixture_tree(tmp_path)
    (tmp_path / "ActiveInferenceSynthetic_Revised.pdf").write_bytes(content)
    with pytest.raises(ValueError, match="Publication (size|hash) mismatch"):
        verify(tmp_path, paths)


def test_broken_link_is_rejected(tmp_path: Path) -> None:
    paths = fixture_tree(tmp_path)
    (tmp_path / "README.md").write_text("[broken](missing.md)\n")
    with pytest.raises(ValueError, match="Broken local link"):
        verify(tmp_path, paths)


def test_untracked_link_is_rejected(tmp_path: Path) -> None:
    paths = fixture_tree(tmp_path)
    (tmp_path / "local-only.md").write_text("Untracked\n")
    (tmp_path / "README.md").write_text("[local](local-only.md)\n")
    with pytest.raises(ValueError, match="Untracked local link"):
        verify(tmp_path, paths)


def test_new_folder_requires_both_guides(tmp_path: Path) -> None:
    paths = fixture_tree(tmp_path)
    (tmp_path / "nested").mkdir()
    (tmp_path / "nested/README.md").write_text("# Nested\n")
    paths.append("nested/README.md")
    with pytest.raises(ValueError, match="Missing maintained folder guide: nested/AGENTS.md"):
        verify(tmp_path, paths)


def test_modified_checksum_list_is_rejected(tmp_path: Path) -> None:
    paths = fixture_tree(tmp_path)
    (tmp_path / "SHA256SUMS.txt").write_text("")
    with pytest.raises(ValueError, match="SHA256SUMS.txt differs"):
        verify(tmp_path, paths)


def test_github_homepage_must_match_root_readme(tmp_path: Path) -> None:
    paths = fixture_tree(tmp_path)
    suffix = "[external](https://example.org)\n[section](#fixture)\n"
    readme = tmp_path / "README.md"
    readme.write_text(readme.read_text() + suffix)
    (tmp_path / ".github").mkdir()
    (tmp_path / ".github/AGENTS.md").write_text("# Automation instructions\n")
    mirror = tmp_path / ".github/README.md"
    mirror.write_text("# Fixture\n[paper](../ActiveInferenceSynthetic_Revised.pdf)\n" + suffix)
    paths.extend([".github/AGENTS.md", ".github/README.md"])
    assert verify(tmp_path, paths)["local_link_paths"] == 2
    mirror.write_text("# Automation only\n")
    with pytest.raises(ValueError, match="GitHub homepage README differs"):
        verify(tmp_path, paths)


def test_development_and_publication_versions() -> None:
    root = Path(__file__).resolve().parents[1]

    def text(name: str) -> str:
        return (root / name).read_text(encoding="utf-8")

    version = tomllib.loads(text("pyproject.toml"))["project"]["version"]
    assert re.fullmatch(r"[0-9]{4}\.[0-9]{2}\.[0-9]{2}(?:\.[1-9][0-9]*)?", version)
    date.fromisoformat(version[:10].replace(".", "-"))
    assert __version__ == figures.__version__ == version
    locked = tomllib.loads(text("uv.lock"))["package"]
    package = [p for p in locked if p["name"] == "active-inference-synthetic"]
    assert len(package) == 1 and package[0]["source"] == {"editable": "."}
    assert package[0]["version"] == ".".join(str(int(p)) for p in version.split("."))

    citation = yaml.safe_load(text("CITATION.cff"))
    deposit = json.loads(text(".zenodo.json"))
    paper = yaml.safe_load(text("docs/manuscript/config.yaml"))
    assert paper["paper"]["version"] == citation["version"] == version
    assert json.loads(text("codemeta.json"))["version"] == deposit["version"] == version
    headings = [
        line
        for line in text("CHANGELOG.md").splitlines()
        if re.match(r"^## \[[0-9]", line)
    ]
    current = [line for line in headings if line.startswith(f"## [{version}]")]
    assert len(current) == 1 and current == headings[:1]
    publication = paper["publication"]
    if publication["release_status"] == "unreleased":
        assert publication["intended_version"] == version
        assert current == [f"## [{version}] (planned)"]
        assert "date-released" not in citation and "publication_date" not in deposit
        for record in (publication, citation, deposit):
            assert not record.get("doi")
    else:
        assert publication["release_status"] == "published"
        released = date.fromisoformat(str(citation["date-released"])).isoformat()
        assert current == [f"## [{version}] - {released}"]


def test_archive_citation_matches_frozen_distribution() -> None:
    root = Path(__file__).resolve().parents[1]
    archive = json.loads((root / "publication.json").read_text(encoding="utf-8"))
    citation = yaml.safe_load((root / "CITATION.cff").read_text(encoding="utf-8"))
    preferred = citation["preferred-citation"]
    assert preferred["version"] == archive["distribution_version"] == "0.6.1"
    assert preferred["doi"] == archive["zenodo_doi"] == "10.5281/zenodo.23396307"
    assert preferred["url"] == archive["zenodo_record"]
    assert archive["concept_doi"] == "10.5281/zenodo.23321280"
    assert archive["scientific_package_version"] == archive["manuscript_version"] == "0.5.0"
    assert archive["release_tag"] == "synthetic-public-v0.6.1"
    assert archive["original_teaching_release"] == "synthetic-teaching-v0.6.0"
    assert archive["lecture_edition"] == "edition_v15"
