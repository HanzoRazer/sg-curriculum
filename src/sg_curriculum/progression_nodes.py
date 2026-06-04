"""
Curriculum Progression Nodes — graph nodes for curriculum content.

Sprint 22: Deterministic curriculum sequencing.

Defines progression nodes with prerequisite and next-step relationships.
Current v1: single nodes for existing curriculum entries (no prerequisites).
"""
from __future__ import annotations

from typing import Dict

from sg_spec.schemas.adaptive_feedback import DiagnosisCode
from sg_spec.schemas.curriculum_progression import (
    CurriculumProgressionNode,
    ProgressionLevel,
)


DEFAULT_PROGRESSION_NODES: Dict[str, CurriculumProgressionNode] = {
    "diminished_orbit_navigation_foundation_v1": CurriculumProgressionNode(
        content_id="diminished_orbit_navigation_foundation_v1",
        diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION.value,
        progression_level=ProgressionLevel.foundation,
        prerequisites=[],
        next_content_ids=[],
        tags=["diminished", "harmony", "foundation"],
    ),
    "timing_grid_alignment_foundation_v1": CurriculumProgressionNode(
        content_id="timing_grid_alignment_foundation_v1",
        diagnosis_code=DiagnosisCode.TIMING_GRID_DEVIATION.value,
        progression_level=ProgressionLevel.foundation,
        prerequisites=[],
        next_content_ids=[],
        tags=["timing", "grid", "foundation"],
    ),
    "single_note_accuracy_foundation_v1": CurriculumProgressionNode(
        content_id="single_note_accuracy_foundation_v1",
        diagnosis_code=DiagnosisCode.WRONG_NOTE.value,
        progression_level=ProgressionLevel.foundation,
        prerequisites=[],
        next_content_ids=[],
        tags=["pitch", "accuracy", "foundation"],
    ),
    "pitch_centering_foundation_v1": CurriculumProgressionNode(
        content_id="pitch_centering_foundation_v1",
        diagnosis_code=DiagnosisCode.PITCH_DEVIATION.value,
        progression_level=ProgressionLevel.foundation,
        prerequisites=[],
        next_content_ids=[],
        tags=["pitch", "intonation", "foundation"],
    ),
}


__all__ = ["DEFAULT_PROGRESSION_NODES"]
