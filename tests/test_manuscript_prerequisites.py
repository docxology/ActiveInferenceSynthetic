"""Clean-checkout manuscript figure prerequisite checks."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _fixture(tmp_path: Path, *, with_figure: bool) -> Path:
    manuscript = tmp_path / "docs" / "manuscript"
    manuscript.mkdir(parents=True)
    (manuscript / "config.yaml").write_text(
        "paper:\n  title: Fixture\n  version: \"0.1\"\nfiles:\n  - 00_abstract.md\n",
        encoding="utf-8",
    )
    (manuscript / "00_abstract.md").write_text(
        "![Generated](../../output/figures/example.png)\n", encoding="utf-8"
    )
    (manuscript / "references.bib").write_text("@misc{example, title={Example}}\n", encoding="utf-8")
    if with_figure:
        figure = tmp_path / "output" / "figures" / "example.png"
        figure.parent.mkdir(parents=True)
        figure.write_bytes(b"png")
    return tmp_path


def test_require_figures_fails_with_actionable_command_in_clean_checkout(tmp_path: Path) -> None:
    root = _fixture(tmp_path, with_figure=False)
    result = subprocess.run(
        [sys.executable, "scripts/check_manuscript.py", "--root", str(root), "--require-figures"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert result.returncode == 1
    output = result.stdout + result.stderr
    assert "manuscript.figures.ready" in output
    assert "scripts/generate_all_figures.py" in output
    assert "output/figures/example.png" in output


def test_require_figures_passes_after_generation(tmp_path: Path) -> None:
    root = _fixture(tmp_path, with_figure=True)
    result = subprocess.run(
        [sys.executable, "scripts/check_manuscript.py", "--root", str(root), "--require-figures"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=60,
        check=False,
    )
    assert result.returncode == 0, result.stdout + result.stderr
    assert "manuscript.figures.ready" in result.stdout


def test_clean_checkout_guide_orders_figure_generation_before_render() -> None:
    guide = (ROOT / "docs" / "manuscript" / "README.md").read_text(encoding="utf-8")
    assert "fresh source checkout" in guide
    assert guide.index("generate_all_figures.py") < guide.index("rendering_pipeline.md")
    rendering = (ROOT / "docs" / "guides" / "manuscript-rendering.md").read_text(encoding="utf-8")
    assert "scripts/generate_all_figures.py" in rendering
    assert "--require-figures" in rendering
