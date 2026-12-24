"""Runtime metadata parity: pyproject, CI workflow, and reader/developer docs.

Parses the real project files so a version bump cannot silently drift from the
documented matrix, action inventory, lint target, or script contract.
"""

from __future__ import annotations

import re
import sys
import tomllib
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = ROOT / ".github/workflows/checks.yml"
WORKFLOW_GUIDE = ROOT / "docs/developer/github_workflows.md"
PYPROJECT = ROOT / "pyproject.toml"
PYTHON_VERSION = ROOT / ".python-version"

USES_PATTERN = re.compile(
    r"uses:\s+(?P<action>[^@\s]+)@(?P<sha>[0-9a-f]+)\s+#\s+"
    r"(?P<comment_action>[^@\s]+)@(?P<version>\S+)"
)
UV_VERSION_PATTERN = re.compile(r'^\s*version:\s*"(?P<version>[^"]+)"\s*$', re.MULTILINE)


def load_pyproject() -> dict:
    return tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))


def load_workflow() -> dict:
    return yaml.safe_load(WORKFLOW.read_text(encoding="utf-8"))


def matrix_versions() -> list[str]:
    return list(load_workflow()["jobs"]["python"]["strategy"]["matrix"]["python-version"])


def guide_table() -> dict[str, str]:
    rows: dict[str, str] = {}
    for line in WORKFLOW_GUIDE.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if len(cells) == 2 and cells[0] != "Setting":
            rows[cells[0]] = cells[1]
    return rows


def documented_actions() -> dict[str, str]:
    actions: dict[str, str] = {}
    for match in USES_PATTERN.finditer(WORKFLOW.read_text(encoding="utf-8")):
        assert match["action"] == match["comment_action"]
        assert len(match["sha"]) == 40, match["action"]
        actions[match["action"].rsplit("/", 1)[-1]] = match["version"].removeprefix("v")
    return actions


def version_tuple(version: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version.split("."))


def test_package_floor_matches_ci_matrix_and_ruff_target() -> None:
    pyproject = load_pyproject()
    requires_python = pyproject["project"]["requires-python"]
    floor_match = re.fullmatch(r">=\s*(\d+\.\d+)", requires_python)
    assert floor_match, requires_python
    floor = floor_match.group(1)

    matrix = matrix_versions()
    assert min(matrix, key=version_tuple) == floor
    assert pyproject["tool"]["ruff"]["target-version"] == f"py{floor.replace('.', '')}"


def test_checkout_pin_matches_latest_ci_entry() -> None:
    pinned = PYTHON_VERSION.read_text(encoding="utf-8").strip()
    assert len(version_tuple(pinned)) == 3
    matrix = matrix_versions()
    assert pinned in matrix
    assert max(matrix, key=version_tuple) == pinned


def test_running_interpreter_matches_pin_when_on_pinned_minor() -> None:
    pinned = PYTHON_VERSION.read_text(encoding="utf-8").strip()
    assert sys.version_info >= (3, 11)
    if sys.version_info[:2] == version_tuple(pinned)[:2]:
        assert ".".join(str(part) for part in sys.version_info[:3]) == pinned


def test_workflow_action_versions_match_guide() -> None:
    guide = guide_table()
    actions = documented_actions()
    assert actions
    for name, version in actions.items():
        assert name in guide, name
        assert f"v{version}" in guide[name], (name, version, guide[name])


def test_workflow_uv_version_matches_guide() -> None:
    match = UV_VERSION_PATTERN.search(WORKFLOW.read_text(encoding="utf-8"))
    assert match
    guide = guide_table()
    assert match["version"] == guide["uv"]


def test_docs_name_the_configured_python_matrix() -> None:
    matrix = matrix_versions()
    guide = guide_table()
    assert "Python matrix" in guide
    for version in matrix:
        assert version in guide["Python matrix"]
    for path in ("docs/CONTRIBUTING.md", "docs/testing_philosophy.md"):
        text = (ROOT / path).read_text(encoding="utf-8")
        for version in matrix:
            assert version in text, (path, version)


def test_supported_floor_is_documented_for_readers() -> None:
    pyproject = load_pyproject()
    floor = re.fullmatch(r">=\s*(\d+\.\d+)", pyproject["project"]["requires-python"])
    assert floor
    for path in ("README.md", ".github/README.md", "docs/quickstart.md"):
        text = (ROOT / path).read_text(encoding="utf-8")
        assert f"Python **{floor.group(1)}+**" in text or f"{floor.group(1)}+" in text


def test_script_guides_match_the_project_owned_hydrator() -> None:
    scripts_doc = (ROOT / "docs/developer/scripts.md").read_text(encoding="utf-8")
    src_doc = (ROOT / "docs/developer/src.md").read_text(encoding="utf-8")
    for text in (scripts_doc, src_doc):
        assert "template injector" not in text.lower()
        assert "manuscript_injection" not in text
    assert "project-owned hydrator" in scripts_doc
    assert "both checkout modes use it" in src_doc
    script_source = (ROOT / "scripts/z_generate_manuscript_variables.py").read_text(
        encoding="utf-8"
    )
    assert "infrastructure" not in script_source
