"""
Documentation governance tests for the Sprint 40 curriculum domain roadmap.

Sprint 40: Composite coaching method — one integrated system.

Documentation-existence and content tests only. They assert that the curriculum
domain roadmap exists and encodes the five-layer domain ladder plus the future
learning domains.
"""
from __future__ import annotations

from pathlib import Path

import pytest

DOCS_DIR = Path(__file__).resolve().parents[1] / "docs"
ROADMAP_DOC = DOCS_DIR / "curriculum_domain_roadmap.md"


def _read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


class TestCurriculumDomainRoadmapDoc:
    """curriculum_domain_roadmap.md exists and encodes the domain ladder."""

    def test_roadmap_doc_exists(self) -> None:
        assert ROADMAP_DOC.exists(), f"missing {ROADMAP_DOC.name}"

    def test_mentions_four_layer_model(self) -> None:
        assert "four-layer model" in _read(ROADMAP_DOC).lower()

    def test_preserves_teacher_authority(self) -> None:
        assert "teacher authority" in _read(ROADMAP_DOC).lower()

    def test_defines_full_domain_ladder(self) -> None:
        text = _read(ROADMAP_DOC).lower()
        for skill in (
            "timing",
            "pitch",
            "technique",
            "chord changes",
            "coordination",
            "song performance",
            "groove",
            "ear training",
            "harmonic function",
            "improvisation",
            "audiation",
            "expression",
        ):
            assert skill in text, f"{skill} missing from domain ladder"

    def test_defines_future_learning_domains(self) -> None:
        text = _read(ROADMAP_DOC).lower()
        assert "future learning domain" in text
        for domain in ("rhythm", "song performance", "ear training"):
            assert domain in text
