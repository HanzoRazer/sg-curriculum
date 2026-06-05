"""
Documentation governance test for Sprint 41 dependency boundary.

Asserts the boundary doc exists and records the one-way dependency direction
sg-coach -> sg-curriculum -> sg-spec with no reverse imports.
"""
from __future__ import annotations

from pathlib import Path

DOC = Path(__file__).resolve().parents[1] / "docs" / "dependency_boundary.md"


def test_dependency_boundary_doc_exists() -> None:
    assert DOC.exists(), "dependency_boundary.md missing"


def test_doc_states_direction_and_forbidden_imports() -> None:
    text = DOC.read_text(encoding="utf-8").lower()
    assert "sg-curriculum" in text and "sg-spec" in text and "sg-coach" in text
    # must forbid reaching back into the legacy monorepo
    for forbidden in ("zone_tritone", "string_master", "shared"):
        assert forbidden in text, f"{forbidden} not addressed in boundary doc"
