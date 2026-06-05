"""
Curriculum Registry — canonical curriculum content definitions.

Sprint 21: Extracted from sg-coach to establish sg-curriculum as curriculum authority.

This module owns:
- drill definitions
- curriculum references
- difficulty metadata
- pedagogical mappings

Core rules:
- Registry content is immutable
- Consumers must copy before mutation
- Deterministic ordering
"""
from __future__ import annotations

from typing import Dict

from sg_spec.schemas.adaptive_feedback import DiagnosisCode
from sg_spec.schemas.curriculum_alignment import (
    CurriculumContentType,
    CurriculumReference,
)
from sg_spec.schemas.drill_resolution import DrillDifficulty


DEFAULT_CURRICULUM_REGISTRY: Dict[DiagnosisCode, CurriculumReference] = {
    DiagnosisCode.DIM_ORBIT_VIOLATION: CurriculumReference(
        content_id="diminished_orbit_navigation_foundation_v1",
        title="Diminished Orbit Navigation Foundation",
        content_type=CurriculumContentType.drill,
        source="sg-curriculum",
        diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION,
        difficulty=DrillDifficulty.beginner,
        tags=["diminished", "harmony", "foundation"],
        params={
            "description": "Practice navigating diminished chord patterns.",
        },
    ),
    DiagnosisCode.TIMING_GRID_DEVIATION: CurriculumReference(
        content_id="timing_grid_alignment_foundation_v1",
        title="Timing Grid Alignment Foundation",
        content_type=CurriculumContentType.drill,
        source="sg-curriculum",
        diagnosis_code=DiagnosisCode.TIMING_GRID_DEVIATION,
        difficulty=DrillDifficulty.beginner,
        tags=["timing", "grid", "foundation"],
        params={
            "description": "Practice timing accuracy and grid alignment.",
        },
    ),
    DiagnosisCode.WRONG_NOTE: CurriculumReference(
        content_id="single_note_accuracy_foundation_v1",
        title="Single Note Accuracy Foundation",
        content_type=CurriculumContentType.drill,
        source="sg-curriculum",
        diagnosis_code=DiagnosisCode.WRONG_NOTE,
        difficulty=DrillDifficulty.beginner,
        tags=["pitch", "accuracy", "foundation"],
        params={
            "description": "Practice single note selection and accuracy.",
        },
    ),
    DiagnosisCode.PITCH_DEVIATION: CurriculumReference(
        content_id="pitch_centering_foundation_v1",
        title="Pitch Centering Foundation",
        content_type=CurriculumContentType.drill,
        source="sg-curriculum",
        diagnosis_code=DiagnosisCode.PITCH_DEVIATION,
        difficulty=DrillDifficulty.beginner,
        tags=["pitch", "intonation", "foundation"],
        params={
            "description": "Practice pitch centering and intonation control.",
        },
    ),
}


__all__ = ["DEFAULT_CURRICULUM_REGISTRY"]
