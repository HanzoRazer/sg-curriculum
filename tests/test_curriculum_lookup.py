"""
Tests for Curriculum Lookup.

Sprint 21: Curriculum lookup helper validation.
"""
import pytest

from sg_spec.schemas.adaptive_feedback import DiagnosisCode
from sg_spec.schemas.curriculum_alignment import CurriculumReference

from sg_curriculum import (
    DEFAULT_CURRICULUM_REGISTRY,
    get_curriculum_for_diagnosis,
    get_curriculum_by_content_id,
    list_curriculum_content,
)


class TestGetCurriculumForDiagnosis:
    """Tests for get_curriculum_for_diagnosis."""

    def test_returns_list(self):
        result = get_curriculum_for_diagnosis(DiagnosisCode.DIM_ORBIT_VIOLATION)
        assert isinstance(result, list)

    def test_returns_references_for_known_code(self):
        result = get_curriculum_for_diagnosis(DiagnosisCode.DIM_ORBIT_VIOLATION)
        assert len(result) == 1
        assert isinstance(result[0], CurriculumReference)

    def test_returns_empty_list_for_unknown_code(self):
        # RUSHING is a valid code but not in the curriculum registry
        result = get_curriculum_for_diagnosis(DiagnosisCode.RUSHING)
        assert result == []

    def test_returns_deep_copy(self):
        result = get_curriculum_for_diagnosis(DiagnosisCode.DIM_ORBIT_VIOLATION)
        original = DEFAULT_CURRICULUM_REGISTRY[DiagnosisCode.DIM_ORBIT_VIOLATION]
        assert result[0] is not original

    def test_mutating_copy_does_not_affect_registry(self):
        result = get_curriculum_for_diagnosis(DiagnosisCode.DIM_ORBIT_VIOLATION)
        original_title = DEFAULT_CURRICULUM_REGISTRY[DiagnosisCode.DIM_ORBIT_VIOLATION].title
        
        # Pydantic models are immutable by default, but tags list could be mutated
        result[0].tags.append("mutated")
        
        # Verify registry is unchanged
        registry_ref = DEFAULT_CURRICULUM_REGISTRY[DiagnosisCode.DIM_ORBIT_VIOLATION]
        assert "mutated" not in registry_ref.tags

    def test_all_diagnosis_codes_work(self):
        for code in [
            DiagnosisCode.DIM_ORBIT_VIOLATION,
            DiagnosisCode.TIMING_GRID_DEVIATION,
            DiagnosisCode.WRONG_NOTE,
            DiagnosisCode.PITCH_DEVIATION,
        ]:
            result = get_curriculum_for_diagnosis(code)
            assert len(result) == 1
            assert result[0].diagnosis_code == code


class TestGetCurriculumByContentId:
    """Tests for get_curriculum_by_content_id."""

    def test_returns_reference_for_known_id(self):
        result = get_curriculum_by_content_id("diminished_orbit_navigation_foundation_v1")
        assert result is not None
        assert isinstance(result, CurriculumReference)

    def test_returns_none_for_unknown_id(self):
        result = get_curriculum_by_content_id("nonexistent_content_id")
        assert result is None

    def test_returns_correct_reference(self):
        result = get_curriculum_by_content_id("timing_grid_alignment_foundation_v1")
        assert result.content_id == "timing_grid_alignment_foundation_v1"
        assert result.diagnosis_code == DiagnosisCode.TIMING_GRID_DEVIATION

    def test_returns_deep_copy(self):
        result = get_curriculum_by_content_id("diminished_orbit_navigation_foundation_v1")
        original = DEFAULT_CURRICULUM_REGISTRY[DiagnosisCode.DIM_ORBIT_VIOLATION]
        assert result is not original

    def test_all_content_ids_findable(self):
        for ref in DEFAULT_CURRICULUM_REGISTRY.values():
            result = get_curriculum_by_content_id(ref.content_id)
            assert result is not None
            assert result.content_id == ref.content_id


class TestListCurriculumContent:
    """Tests for list_curriculum_content."""

    def test_returns_list(self):
        result = list_curriculum_content()
        assert isinstance(result, list)

    def test_returns_all_content(self):
        result = list_curriculum_content()
        assert len(result) == len(DEFAULT_CURRICULUM_REGISTRY)

    def test_returns_curriculum_references(self):
        result = list_curriculum_content()
        for ref in result:
            assert isinstance(ref, CurriculumReference)

    def test_returns_deep_copies(self):
        result = list_curriculum_content()
        for ref in result:
            original = DEFAULT_CURRICULUM_REGISTRY.get(ref.diagnosis_code)
            if original:
                assert ref is not original

    def test_sorted_by_difficulty_then_content_id(self):
        result = list_curriculum_content()
        
        # All current content is beginner, so just check content_id sort
        content_ids = [r.content_id for r in result]
        
        # Verify sorted (all beginner, so alphabetical by content_id)
        assert content_ids == sorted(content_ids)

    def test_deterministic_ordering(self):
        result1 = list_curriculum_content()
        result2 = list_curriculum_content()
        
        ids1 = [r.content_id for r in result1]
        ids2 = [r.content_id for r in result2]
        
        assert ids1 == ids2

    def test_contains_expected_content_ids(self):
        result = list_curriculum_content()
        content_ids = {r.content_id for r in result}
        
        assert "diminished_orbit_navigation_foundation_v1" in content_ids
        assert "timing_grid_alignment_foundation_v1" in content_ids
        assert "single_note_accuracy_foundation_v1" in content_ids
        assert "pitch_centering_foundation_v1" in content_ids
