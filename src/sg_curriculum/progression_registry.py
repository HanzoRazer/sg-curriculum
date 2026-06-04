"""
Curriculum Progression Registry — progression paths for curriculum content.

Sprint 22: Deterministic curriculum sequencing.

Defines progression paths mapping DiagnosisCode to ordered curriculum content.
Current v1: single-item paths for existing curriculum entries.
"""
from __future__ import annotations

from typing import Dict

from sg_spec.schemas.adaptive_feedback import DiagnosisCode
from sg_spec.schemas.curriculum_progression import (
    CurriculumProgressionPath,
    ProgressionLevel,
)


DEFAULT_PROGRESSION_REGISTRY: Dict[str, CurriculumProgressionPath] = {
    DiagnosisCode.DIM_ORBIT_VIOLATION.value: CurriculumProgressionPath(
        diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION.value,
        ordered_content_ids=["diminished_orbit_navigation_foundation_v1"],
        progression_levels=[ProgressionLevel.foundation],
    ),
    DiagnosisCode.TIMING_GRID_DEVIATION.value: CurriculumProgressionPath(
        diagnosis_code=DiagnosisCode.TIMING_GRID_DEVIATION.value,
        ordered_content_ids=["timing_grid_alignment_foundation_v1"],
        progression_levels=[ProgressionLevel.foundation],
    ),
    DiagnosisCode.WRONG_NOTE.value: CurriculumProgressionPath(
        diagnosis_code=DiagnosisCode.WRONG_NOTE.value,
        ordered_content_ids=["single_note_accuracy_foundation_v1"],
        progression_levels=[ProgressionLevel.foundation],
    ),
    DiagnosisCode.PITCH_DEVIATION.value: CurriculumProgressionPath(
        diagnosis_code=DiagnosisCode.PITCH_DEVIATION.value,
        ordered_content_ids=["pitch_centering_foundation_v1"],
        progression_levels=[ProgressionLevel.foundation],
    ),
}


__all__ = ["DEFAULT_PROGRESSION_REGISTRY"]
