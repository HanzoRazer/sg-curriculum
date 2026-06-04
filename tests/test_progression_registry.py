"""
Tests for Curriculum Progression Registry.

Sprint 22: Deterministic curriculum sequencing.
"""
from __future__ import annotations

import pytest

from sg_spec.schemas.adaptive_feedback import DiagnosisCode
from sg_spec.schemas.curriculum_progression import (
    CurriculumProgressionPath,
    ProgressionLevel,
)

from sg_curriculum.progression_registry import DEFAULT_PROGRESSION_REGISTRY


class TestProgressionRegistryLoads:
    """Test that the progression registry loads correctly."""

    def test_registry_exists(self) -> None:
        assert DEFAULT_PROGRESSION_REGISTRY is not None

    def test_registry_is_dict(self) -> None:
        assert isinstance(DEFAULT_PROGRESSION_REGISTRY, dict)

    def test_registry_not_empty(self) -> None:
        assert len(DEFAULT_PROGRESSION_REGISTRY) > 0

    def test_registry_has_expected_count(self) -> None:
        assert len(DEFAULT_PROGRESSION_REGISTRY) == 4


class TestProgressionRegistryKeys:
    """Test that registry keys are valid DiagnosisCode values."""

    def test_all_keys_are_diagnosis_code_values(self) -> None:
        valid_codes = {code.value for code in DiagnosisCode}
        for key in DEFAULT_PROGRESSION_REGISTRY.keys():
            assert key in valid_codes, f"Key '{key}' not a valid DiagnosisCode"

    def test_dim_orbit_violation_present(self) -> None:
        assert DiagnosisCode.DIM_ORBIT_VIOLATION.value in DEFAULT_PROGRESSION_REGISTRY

    def test_timing_grid_deviation_present(self) -> None:
        assert DiagnosisCode.TIMING_GRID_DEVIATION.value in DEFAULT_PROGRESSION_REGISTRY

    def test_wrong_note_present(self) -> None:
        assert DiagnosisCode.WRONG_NOTE.value in DEFAULT_PROGRESSION_REGISTRY

    def test_pitch_deviation_present(self) -> None:
        assert DiagnosisCode.PITCH_DEVIATION.value in DEFAULT_PROGRESSION_REGISTRY


class TestProgressionRegistryValues:
    """Test that registry values are valid CurriculumProgressionPath."""

    def test_all_values_are_progression_paths(self) -> None:
        for path in DEFAULT_PROGRESSION_REGISTRY.values():
            assert isinstance(path, CurriculumProgressionPath)

    def test_all_values_have_diagnosis_code(self) -> None:
        for path in DEFAULT_PROGRESSION_REGISTRY.values():
            assert path.diagnosis_code is not None
            assert len(path.diagnosis_code) > 0

    def test_all_values_have_ordered_content_ids(self) -> None:
        for path in DEFAULT_PROGRESSION_REGISTRY.values():
            assert path.ordered_content_ids is not None
            assert len(path.ordered_content_ids) > 0

    def test_all_values_have_progression_levels(self) -> None:
        for path in DEFAULT_PROGRESSION_REGISTRY.values():
            assert path.progression_levels is not None
            assert len(path.progression_levels) > 0

    def test_content_ids_match_progression_levels_length(self) -> None:
        for key, path in DEFAULT_PROGRESSION_REGISTRY.items():
            assert len(path.ordered_content_ids) == len(path.progression_levels), (
                f"Path '{key}': ordered_content_ids length "
                f"({len(path.ordered_content_ids)}) != progression_levels length "
                f"({len(path.progression_levels)})"
            )

    def test_diagnosis_code_matches_key(self) -> None:
        for key, path in DEFAULT_PROGRESSION_REGISTRY.items():
            assert path.diagnosis_code == key


class TestProgressionRegistryContent:
    """Test specific content in the registry."""

    def test_dim_orbit_path_content(self) -> None:
        path = DEFAULT_PROGRESSION_REGISTRY[DiagnosisCode.DIM_ORBIT_VIOLATION.value]
        assert path.ordered_content_ids == ["diminished_orbit_navigation_foundation_v1"]
        assert path.progression_levels == [ProgressionLevel.foundation]

    def test_timing_grid_path_content(self) -> None:
        path = DEFAULT_PROGRESSION_REGISTRY[DiagnosisCode.TIMING_GRID_DEVIATION.value]
        assert path.ordered_content_ids == ["timing_grid_alignment_foundation_v1"]
        assert path.progression_levels == [ProgressionLevel.foundation]

    def test_wrong_note_path_content(self) -> None:
        path = DEFAULT_PROGRESSION_REGISTRY[DiagnosisCode.WRONG_NOTE.value]
        assert path.ordered_content_ids == ["single_note_accuracy_foundation_v1"]
        assert path.progression_levels == [ProgressionLevel.foundation]

    def test_pitch_deviation_path_content(self) -> None:
        path = DEFAULT_PROGRESSION_REGISTRY[DiagnosisCode.PITCH_DEVIATION.value]
        assert path.ordered_content_ids == ["pitch_centering_foundation_v1"]
        assert path.progression_levels == [ProgressionLevel.foundation]


class TestProgressionRegistryDeterminism:
    """Test that registry access is deterministic."""

    def test_multiple_access_returns_same_keys(self) -> None:
        keys1 = list(DEFAULT_PROGRESSION_REGISTRY.keys())
        keys2 = list(DEFAULT_PROGRESSION_REGISTRY.keys())
        assert keys1 == keys2

    def test_multiple_access_returns_same_values(self) -> None:
        for key in DEFAULT_PROGRESSION_REGISTRY.keys():
            path1 = DEFAULT_PROGRESSION_REGISTRY[key]
            path2 = DEFAULT_PROGRESSION_REGISTRY[key]
            assert path1.diagnosis_code == path2.diagnosis_code
            assert path1.ordered_content_ids == path2.ordered_content_ids
            assert path1.progression_levels == path2.progression_levels
