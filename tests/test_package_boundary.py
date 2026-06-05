"""
Strict package-boundary guard (Sprint 43).

sg-curriculum is the curriculum CONTENT authority. It must not ship
runtime/evaluation policy logic. Concretely: the ONLY top-level Python package
under src/ may be `sg_curriculum`.

This prevents foreign namespaces (e.g. a stray `sg_coach` carrying coach policy
logic) from riding onto sys.path via the src-layout editable install and
corrupting import resolution across the workspace — runtime/evaluation authority
belongs to sg-engine / sg-coach, not here.
"""
from __future__ import annotations

from pathlib import Path

SRC = Path(__file__).resolve().parents[1] / "src"
ALLOWED_PACKAGES = {"sg_curriculum"}


def _top_level_packages(src: Path) -> set[str]:
    return {
        p.name
        for p in src.iterdir()
        if p.is_dir() and (p / "__init__.py").exists()
    }


def _top_level_modules(src: Path) -> set[str]:
    return {p.stem for p in src.glob("*.py")}


def test_only_sg_curriculum_package_under_src() -> None:
    foreign = _top_level_packages(SRC) - ALLOWED_PACKAGES
    assert not foreign, (
        f"Foreign top-level package(s) under src/: {sorted(foreign)}. "
        "sg-curriculum is the content authority; runtime/evaluation policy "
        "must live in sg-engine/sg-coach, not in the curriculum repo."
    )


def test_no_loose_top_level_modules_under_src() -> None:
    loose = _top_level_modules(SRC)
    assert not loose, (
        f"Loose top-level module(s) under src/: {sorted(loose)}. "
        "Everything under src/ must live inside the sg_curriculum package."
    )
