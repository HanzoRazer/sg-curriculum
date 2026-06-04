"""
Tests for Curriculum Registry.

Sprint 21: Curriculum extraction validation.
"""
import pytest

from sg_spec.schemas.adaptive_feedback import DiagnosisCode
from sg_spec.schemas.curriculum_alignment import CurriculumContentType, CurriculumReference
from sg_spec.schemas.drill_resolution import DrillDifficulty

from sg_curriculum import DEFAULT_CURRICULUM_REGISTRY


class TestRegistryLoads:
    """Tests for registry loading."""

    def test_registry_exists(self):
        assert DEFAULT_CURRICULUM_REGISTRY is not None

    def test_registry_is_dict(self):
        assert isinstance(DEFAULT_CURRICULUM_REGISTRY, dict)

    def test_registry_not_empty(self):
        assert len(DEFAULT_CURRICULUM_REGISTRY) > 0

    def test_registry_has_expected_count(self):
        assert len(DEFAULT_CURRICULUM_REGISTRY) == 4


class TestRegistryKeys:
    """Tests for registry key types."""

    def test_all_keys_are_diagnosis_codes(self):
        for key in DEFAULT_CURRICULUM_REGISTRY.keys():
            assert isinstance(key, DiagnosisCode)

    def test_dim_orbit_violation_present(self):
        assert DiagnosisCode.DIM_ORBIT_VIOLATION in DEFAULT_CURRICULUM_REGISTRY

    def test_timing_grid_deviation_present(self):
        assert DiagnosisCode.TIMING_GRID_DEVIATION in DEFAULT_CURRICULUM_REGISTRY

    def test_wrong_note_present(self):
        assert DiagnosisCode.WRONG_NOTE in DEFAULT_CURRICULUM_REGISTRY

    def test_pitch_deviation_present(self):
        assert DiagnosisCode.PITCH_DEVIATION in DEFAULT_CURRICULUM_REGISTRY


class TestRegistryValues:
    """Tests for registry value types."""

    def test_all_values_are_curriculum_references(self):
        for value in DEFAULT_CURRICULUM_REGISTRY.values():
            assert isinstance(value, CurriculumReference)

    def test_all_values_have_content_id(self):
        for value in DEFAULT_CURRICULUM_REGISTRY.values():
            assert value.content_id is not None
            assert len(value.content_id) > 0

    def test_all_values_have_title(self):
        for value in DEFAULT_CURRICULUM_REGISTRY.values():
            assert value.title is not None
            assert len(value.title) > 0

    def test_all_values_are_drills(self):
        for value in DEFAULT_CURRICULUM_REGISTRY.values():
            assert value.content_type == CurriculumContentType.drill

    def test_all_values_have_difficulty(self):
        for value in DEFAULT_CURRICULUM_REGISTRY.values():
            assert value.difficulty is not None
            assert isinstance(value.difficulty, DrillDifficulty)

    def test_all_values_have_tags(self):
        for value in DEFAULT_CURRICULUM_REGISTRY.values():
            assert value.tags is not None
            assert len(value.tags) > 0

    def test_all_values_have_source(self):
        for value in DEFAULT_CURRICULUM_REGISTRY.values():
            assert value.source == "sg-curriculum"


class TestContentIdUniqueness:
    """Tests for content ID uniqueness."""

    def test_content_ids_are_unique(self):
        content_ids = [ref.content_id for ref in DEFAULT_CURRICULUM_REGISTRY.values()]
        assert len(content_ids) == len(set(content_ids))

    def test_specific_content_ids_exist(self):
        content_ids = {ref.content_id for ref in DEFAULT_CURRICULUM_REGISTRY.values()}
        assert "diminished_orbit_navigation_foundation_v1" in content_ids
        assert "timing_grid_alignment_foundation_v1" in content_ids
        assert "single_note_accuracy_foundation_v1" in content_ids
        assert "pitch_centering_foundation_v1" in content_ids


class TestRegistryDeterminism:
    """Tests for registry determinism."""

    def test_multiple_access_returns_same_keys(self):
        keys1 = list(DEFAULT_CURRICULUM_REGISTRY.keys())
        keys2 = list(DEFAULT_CURRICULUM_REGISTRY.keys())
        assert keys1 == keys2

    def test_multiple_access_returns_same_values(self):
        for code in DEFAULT_CURRICULUM_REGISTRY:
            ref1 = DEFAULT_CURRICULUM_REGISTRY[code]
            ref2 = DEFAULT_CURRICULUM_REGISTRY[code]
            assert ref1.content_id == ref2.content_id
            assert ref1.title == ref2.title


class TestRegistryImmutability:
    """Tests for registry immutability behavior."""

    def test_direct_access_returns_same_object(self):
        ref1 = DEFAULT_CURRICULUM_REGISTRY[DiagnosisCode.DIM_ORBIT_VIOLATION]
        ref2 = DEFAULT_CURRICULUM_REGISTRY[DiagnosisCode.DIM_ORBIT_VIOLATION]
        assert ref1 is ref2

    def test_registry_values_are_not_none(self):
        for code in DiagnosisCode:
            if code in DEFAULT_CURRICULUM_REGISTRY:
                assert DEFAULT_CURRICULUM_REGISTRY[code] is not None
