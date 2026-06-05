"""
Curriculum Progression Lookup — helpers for curriculum progression.

Sprint 22: Deterministic curriculum sequencing.

Provides:
- get_progression_path(): Get path for a diagnosis code
- get_progression_node(): Get node for a content ID
- get_next_curriculum_step(): Get next recommended step
- mark_content_completed(): Update progress state
"""
from __future__ import annotations

from typing import Optional

from sg_spec.schemas.adaptive_feedback import DiagnosisCode
from sg_spec.schemas.curriculum_progression import (
    CurriculumProgressionNode,
    CurriculumProgressionPath,
    CurriculumProgressState,
    CurriculumRecommendation,
)

from .progression_registry import DEFAULT_PROGRESSION_REGISTRY
from .progression_nodes import DEFAULT_PROGRESSION_NODES


def get_progression_path(
    diagnosis_code: DiagnosisCode,
) -> Optional[CurriculumProgressionPath]:
    """
    Get the progression path for a diagnosis code.

    Parameters
    ----------
    diagnosis_code:
        The diagnosis code to look up.

    Returns
    -------
    CurriculumProgressionPath if found, None otherwise.

    Notes
    -----
    Returns a copy to prevent registry mutation.
    """
    path = DEFAULT_PROGRESSION_REGISTRY.get(diagnosis_code.value)
    if path is None:
        return None
    return path.model_copy(deep=True)


def get_progression_node(
    content_id: str,
) -> Optional[CurriculumProgressionNode]:
    """
    Get the progression node for a content ID.

    Parameters
    ----------
    content_id:
        The content ID to look up.

    Returns
    -------
    CurriculumProgressionNode if found, None otherwise.

    Notes
    -----
    Returns a copy to prevent registry mutation.
    """
    node = DEFAULT_PROGRESSION_NODES.get(content_id)
    if node is None:
        return None
    return node.model_copy(deep=True)


def _check_prerequisites_satisfied(
    node: CurriculumProgressionNode,
    completed_content_ids: list[str],
) -> bool:
    """Check if all required prerequisites are completed."""
    for prereq in node.prerequisites:
        if prereq.required and prereq.content_id not in completed_content_ids:
            return False
    return True


def get_next_curriculum_step(
    *,
    diagnosis_code: DiagnosisCode,
    progress_state: CurriculumProgressState,
) -> Optional[CurriculumRecommendation]:
    """
    Get the next recommended curriculum step.

    Parameters
    ----------
    diagnosis_code:
        The diagnosis code to get next step for.
    progress_state:
        Current student progress state.

    Returns
    -------
    CurriculumRecommendation if a next step exists, None otherwise.

    Notes
    -----
    Rules:
    1. Find progression path for diagnosis.
    2. Skip completed content_ids.
    3. Return first incomplete step.
    4. Verify prerequisites satisfied.
    5. Return deterministic next recommendation.

    Deferred content is skipped unless no other option available.
    """
    path = get_progression_path(diagnosis_code)
    if path is None:
        return None

    completed = set(progress_state.completed_content_ids)
    deferred = set(progress_state.deferred_content_ids)

    # First pass: find first incomplete, non-deferred step
    for i, content_id in enumerate(path.ordered_content_ids):
        if content_id in completed:
            continue
        if content_id in deferred:
            continue

        node = get_progression_node(content_id)
        if node is None:
            continue

        prereqs_satisfied = _check_prerequisites_satisfied(
            node, progress_state.completed_content_ids
        )

        return CurriculumRecommendation(
            content_id=content_id,
            diagnosis_code=diagnosis_code.value,
            progression_level=path.progression_levels[i],
            reason="First incomplete step in progression path",
            prerequisite_satisfied=prereqs_satisfied,
            recommended_next=prereqs_satisfied,
        )

    # Second pass: if all non-deferred completed, try deferred
    for i, content_id in enumerate(path.ordered_content_ids):
        if content_id in completed:
            continue
        if content_id not in deferred:
            continue

        node = get_progression_node(content_id)
        if node is None:
            continue

        prereqs_satisfied = _check_prerequisites_satisfied(
            node, progress_state.completed_content_ids
        )

        return CurriculumRecommendation(
            content_id=content_id,
            diagnosis_code=diagnosis_code.value,
            progression_level=path.progression_levels[i],
            reason="Deferred content (no other options available)",
            prerequisite_satisfied=prereqs_satisfied,
            recommended_next=prereqs_satisfied,
        )

    # All completed
    return None


def mark_content_completed(
    progress_state: CurriculumProgressState,
    content_id: str,
) -> CurriculumProgressState:
    """
    Mark content as completed in progress state.

    Parameters
    ----------
    progress_state:
        Current progress state.
    content_id:
        Content ID to mark as completed.

    Returns
    -------
    New CurriculumProgressState with content marked completed.

    Notes
    -----
    - Immutable update (returns new state)
    - Prevents duplicates in completed_content_ids
    - Removes from active_content_ids if present
    - Does not remove from deferred_content_ids
    """
    new_completed = list(progress_state.completed_content_ids)
    if content_id not in new_completed:
        new_completed.append(content_id)

    new_active = [
        cid for cid in progress_state.active_content_ids
        if cid != content_id
    ]

    return CurriculumProgressState(
        student_id=progress_state.student_id,
        completed_content_ids=new_completed,
        active_content_ids=new_active,
        deferred_content_ids=list(progress_state.deferred_content_ids),
        version=progress_state.version,
    )


__all__ = [
    "get_progression_path",
    "get_progression_node",
    "get_next_curriculum_step",
    "mark_content_completed",
]
