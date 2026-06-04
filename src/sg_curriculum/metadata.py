"""
Curriculum Metadata — helpers for curriculum introspection.

Sprint 21: Metadata extraction from registry.
Sprint 22: Added progression level metadata.
"""
from __future__ import annotations

from typing import Set

from sg_spec.schemas.curriculum_progression import ProgressionLevel
from sg_spec.schemas.drill_resolution import DrillDifficulty

from .curriculum_registry import DEFAULT_CURRICULUM_REGISTRY
from .progression_registry import DEFAULT_PROGRESSION_REGISTRY


def curriculum_tags() -> Set[str]:
    """
    Get all unique tags from curriculum registry.

    Returns
    -------
    Set of all tags used across all curriculum entries.
    """
    tags: Set[str] = set()
    for ref in DEFAULT_CURRICULUM_REGISTRY.values():
        if ref.tags:
            tags.update(ref.tags)
    return tags


def curriculum_difficulties() -> Set[DrillDifficulty]:
    """
    Get all unique difficulties from curriculum registry.

    Returns
    -------
    Set of all DrillDifficulty values used in curriculum.
    """
    difficulties: Set[DrillDifficulty] = set()
    for ref in DEFAULT_CURRICULUM_REGISTRY.values():
        if ref.difficulty is not None:
            difficulties.add(ref.difficulty)
    return difficulties


def progression_levels() -> Set[ProgressionLevel]:
    """
    Get all unique progression levels from progression registry.

    Returns
    -------
    Set of all ProgressionLevel values used in progression paths.
    """
    levels: Set[ProgressionLevel] = set()
    for path in DEFAULT_PROGRESSION_REGISTRY.values():
        levels.update(path.progression_levels)
    return levels


__all__ = [
    "curriculum_tags",
    "curriculum_difficulties",
    "progression_levels",
]
