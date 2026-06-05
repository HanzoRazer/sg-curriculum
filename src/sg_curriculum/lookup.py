"""
Curriculum Lookup — helpers for querying curriculum content.

Sprint 21: Canonical lookup interface for curriculum access.

Core rules:
- Return deep copies (never mutate registry)
- Deterministic ordering
- Unknown lookups return None or empty list
"""
from __future__ import annotations

from typing import List, Optional

from sg_spec.schemas.adaptive_feedback import DiagnosisCode
from sg_spec.schemas.curriculum_alignment import CurriculumReference

from .curriculum_registry import DEFAULT_CURRICULUM_REGISTRY


def get_curriculum_for_diagnosis(
    diagnosis_code: DiagnosisCode,
) -> List[CurriculumReference]:
    """
    Get curriculum references for a diagnosis code.

    Parameters
    ----------
    diagnosis_code:
        The diagnosis code to look up.

    Returns
    -------
    List of CurriculumReference copies. Empty list if no alignment exists.

    Notes
    -----
    Returns deep copies to prevent registry mutation.
    Currently returns at most one reference per diagnosis code,
    but returns a list for future extensibility.
    """
    if diagnosis_code not in DEFAULT_CURRICULUM_REGISTRY:
        return []

    ref = DEFAULT_CURRICULUM_REGISTRY[diagnosis_code]
    return [ref.model_copy(deep=True)]


def get_curriculum_by_content_id(
    content_id: str,
) -> Optional[CurriculumReference]:
    """
    Get a curriculum reference by content ID.

    Parameters
    ----------
    content_id:
        The content ID to look up.

    Returns
    -------
    CurriculumReference copy if found, None otherwise.

    Notes
    -----
    Linear scan of registry. Returns deep copy.
    """
    for ref in DEFAULT_CURRICULUM_REGISTRY.values():
        if ref.content_id == content_id:
            return ref.model_copy(deep=True)
    return None


def list_curriculum_content() -> List[CurriculumReference]:
    """
    List all curriculum content.

    Returns
    -------
    List of CurriculumReference copies, sorted by difficulty then content_id.

    Notes
    -----
    Returns deep copies to prevent registry mutation.
    """
    refs = [ref.model_copy(deep=True) for ref in DEFAULT_CURRICULUM_REGISTRY.values()]

    difficulty_order = {
        "beginner": 0,
        "intermediate": 1,
        "advanced": 2,
    }

    refs.sort(key=lambda r: (
        difficulty_order.get(r.difficulty.value if r.difficulty else "beginner", 0),
        r.content_id,
    ))

    return refs


__all__ = [
    "get_curriculum_for_diagnosis",
    "get_curriculum_by_content_id",
    "list_curriculum_content",
]
