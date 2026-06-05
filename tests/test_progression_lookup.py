"""
Tests for Curriculum Progression Lookup.

Sprint 22: Deterministic curriculum sequencing.

Uses custom test registries with multi-step paths to prove traversal logic.
"""
from __future__ import annotations

from typing import Dict
from unittest.mock import patch

import pytest

from sg_spec.schemas.adaptive_feedback import DiagnosisCode
from sg_spec.schemas.curriculum_progression import (
    CurriculumPrerequisite,
    CurriculumProgressionNode,
    CurriculumProgressionPath,
    CurriculumProgressState,
    CurriculumRecommendation,
    ProgressionLevel,
)

from sg_curriculum.progression_lookup import (
    get_progression_path,
    get_progression_node,
    get_next_curriculum_step,
    mark_content_completed,
)


# --- Test Fixtures: Multi-step test registry ---

TEST_MULTI_STEP_REGISTRY: Dict[str, CurriculumProgressionPath] = {
    DiagnosisCode.DIM_ORBIT_VIOLATION.value: CurriculumProgressionPath(
        diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION.value,
        ordered_content_ids=[
            "dim_orbit_foundation_v1",
            "dim_orbit_beginner_v1",
            "dim_orbit_intermediate_v1",
        ],
        progression_levels=[
            ProgressionLevel.foundation,
            ProgressionLevel.beginner,
            ProgressionLevel.intermediate,
        ],
    ),
}

TEST_MULTI_STEP_NODES: Dict[str, CurriculumProgressionNode] = {
    "dim_orbit_foundation_v1": CurriculumProgressionNode(
        content_id="dim_orbit_foundation_v1",
        diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION.value,
        progression_level=ProgressionLevel.foundation,
        prerequisites=[],
        next_content_ids=["dim_orbit_beginner_v1"],
        tags=["diminished", "foundation"],
    ),
    "dim_orbit_beginner_v1": CurriculumProgressionNode(
        content_id="dim_orbit_beginner_v1",
        diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION.value,
        progression_level=ProgressionLevel.beginner,
        prerequisites=[
            CurriculumPrerequisite(content_id="dim_orbit_foundation_v1", required=True),
        ],
        next_content_ids=["dim_orbit_intermediate_v1"],
        tags=["diminished", "beginner"],
    ),
    "dim_orbit_intermediate_v1": CurriculumProgressionNode(
        content_id="dim_orbit_intermediate_v1",
        diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION.value,
        progression_level=ProgressionLevel.intermediate,
        prerequisites=[
            CurriculumPrerequisite(content_id="dim_orbit_beginner_v1", required=True),
        ],
        next_content_ids=[],
        tags=["diminished", "intermediate"],
    ),
}


class TestGetProgressionPath:
    """Test get_progression_path lookup."""

    def test_returns_path_for_known_code(self) -> None:
        path = get_progression_path(DiagnosisCode.DIM_ORBIT_VIOLATION)
        assert path is not None
        assert isinstance(path, CurriculumProgressionPath)

    def test_returns_none_for_unknown_code(self) -> None:
        path = get_progression_path(DiagnosisCode.RUSHING)
        assert path is None

    def test_returns_correct_diagnosis_code(self) -> None:
        path = get_progression_path(DiagnosisCode.TIMING_GRID_DEVIATION)
        assert path is not None
        assert path.diagnosis_code == DiagnosisCode.TIMING_GRID_DEVIATION.value

    def test_returns_deep_copy(self) -> None:
        path1 = get_progression_path(DiagnosisCode.WRONG_NOTE)
        path2 = get_progression_path(DiagnosisCode.WRONG_NOTE)
        assert path1 is not path2

    def test_mutating_copy_does_not_affect_registry(self) -> None:
        path = get_progression_path(DiagnosisCode.PITCH_DEVIATION)
        assert path is not None
        original_ids = list(path.ordered_content_ids)
        path.ordered_content_ids.append("fake_content_id")

        path2 = get_progression_path(DiagnosisCode.PITCH_DEVIATION)
        assert path2 is not None
        assert path2.ordered_content_ids == original_ids


class TestGetProgressionNode:
    """Test get_progression_node lookup."""

    def test_returns_node_for_known_id(self) -> None:
        node = get_progression_node("diminished_orbit_navigation_foundation_v1")
        assert node is not None
        assert isinstance(node, CurriculumProgressionNode)

    def test_returns_none_for_unknown_id(self) -> None:
        node = get_progression_node("nonexistent_content_id")
        assert node is None

    def test_returns_correct_content_id(self) -> None:
        node = get_progression_node("timing_grid_alignment_foundation_v1")
        assert node is not None
        assert node.content_id == "timing_grid_alignment_foundation_v1"

    def test_returns_deep_copy(self) -> None:
        node1 = get_progression_node("single_note_accuracy_foundation_v1")
        node2 = get_progression_node("single_note_accuracy_foundation_v1")
        assert node1 is not node2

    def test_mutating_copy_does_not_affect_registry(self) -> None:
        node = get_progression_node("pitch_centering_foundation_v1")
        assert node is not None
        original_tags = list(node.tags)
        node.tags.append("fake_tag")

        node2 = get_progression_node("pitch_centering_foundation_v1")
        assert node2 is not None
        assert node2.tags == original_tags


class TestGetNextCurriculumStepBasic:
    """Test get_next_curriculum_step with default registry."""

    def test_returns_first_step_for_empty_progress(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=[],
            active_content_ids=[],
            deferred_content_ids=[],
        )
        rec = get_next_curriculum_step(
            diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION,
            progress_state=progress,
        )
        assert rec is not None
        assert rec.content_id == "diminished_orbit_navigation_foundation_v1"
        assert rec.prerequisite_satisfied is True
        assert rec.recommended_next is True

    def test_returns_none_when_all_completed(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=["diminished_orbit_navigation_foundation_v1"],
            active_content_ids=[],
            deferred_content_ids=[],
        )
        rec = get_next_curriculum_step(
            diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION,
            progress_state=progress,
        )
        assert rec is None

    def test_returns_none_for_unknown_diagnosis(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=[],
        )
        rec = get_next_curriculum_step(
            diagnosis_code=DiagnosisCode.RUSHING,
            progress_state=progress,
        )
        assert rec is None

    def test_returns_recommendation_with_correct_fields(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=[],
        )
        rec = get_next_curriculum_step(
            diagnosis_code=DiagnosisCode.TIMING_GRID_DEVIATION,
            progress_state=progress,
        )
        assert rec is not None
        assert rec.content_id == "timing_grid_alignment_foundation_v1"
        assert rec.diagnosis_code == DiagnosisCode.TIMING_GRID_DEVIATION.value
        assert rec.progression_level == ProgressionLevel.foundation
        assert rec.reason is not None
        assert len(rec.reason) > 0


class TestGetNextCurriculumStepMultiStep:
    """Test get_next_curriculum_step with multi-step test registry."""

    @pytest.fixture(autouse=True)
    def use_test_registry(self) -> None:
        """Patch registries with multi-step test data."""
        with patch(
            "sg_curriculum.progression_lookup.DEFAULT_PROGRESSION_REGISTRY",
            TEST_MULTI_STEP_REGISTRY,
        ), patch(
            "sg_curriculum.progression_lookup.DEFAULT_PROGRESSION_NODES",
            TEST_MULTI_STEP_NODES,
        ):
            yield

    def test_returns_first_step_for_empty_progress(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=[],
        )
        rec = get_next_curriculum_step(
            diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION,
            progress_state=progress,
        )
        assert rec is not None
        assert rec.content_id == "dim_orbit_foundation_v1"
        assert rec.progression_level == ProgressionLevel.foundation
        assert rec.prerequisite_satisfied is True

    def test_advances_to_second_step_after_first_completed(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=["dim_orbit_foundation_v1"],
        )
        rec = get_next_curriculum_step(
            diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION,
            progress_state=progress,
        )
        assert rec is not None
        assert rec.content_id == "dim_orbit_beginner_v1"
        assert rec.progression_level == ProgressionLevel.beginner
        assert rec.prerequisite_satisfied is True

    def test_advances_to_third_step_after_two_completed(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=[
                "dim_orbit_foundation_v1",
                "dim_orbit_beginner_v1",
            ],
        )
        rec = get_next_curriculum_step(
            diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION,
            progress_state=progress,
        )
        assert rec is not None
        assert rec.content_id == "dim_orbit_intermediate_v1"
        assert rec.progression_level == ProgressionLevel.intermediate
        assert rec.prerequisite_satisfied is True

    def test_returns_none_when_all_three_completed(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=[
                "dim_orbit_foundation_v1",
                "dim_orbit_beginner_v1",
                "dim_orbit_intermediate_v1",
            ],
        )
        rec = get_next_curriculum_step(
            diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION,
            progress_state=progress,
        )
        assert rec is None

    def test_prerequisite_not_satisfied_when_skipping(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=["dim_orbit_foundation_v1"],
            active_content_ids=["dim_orbit_beginner_v1"],
        )
        # Mark beginner as deferred, so it tries intermediate
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=["dim_orbit_foundation_v1"],
            deferred_content_ids=["dim_orbit_beginner_v1"],
        )
        rec = get_next_curriculum_step(
            diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION,
            progress_state=progress,
        )
        assert rec is not None
        assert rec.content_id == "dim_orbit_intermediate_v1"
        assert rec.prerequisite_satisfied is False
        assert rec.recommended_next is False


class TestGetNextCurriculumStepDeferred:
    """Test deferred content handling."""

    @pytest.fixture(autouse=True)
    def use_test_registry(self) -> None:
        """Patch registries with multi-step test data."""
        with patch(
            "sg_curriculum.progression_lookup.DEFAULT_PROGRESSION_REGISTRY",
            TEST_MULTI_STEP_REGISTRY,
        ), patch(
            "sg_curriculum.progression_lookup.DEFAULT_PROGRESSION_NODES",
            TEST_MULTI_STEP_NODES,
        ):
            yield

    def test_skips_deferred_in_first_pass(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=[],
            deferred_content_ids=["dim_orbit_foundation_v1"],
        )
        rec = get_next_curriculum_step(
            diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION,
            progress_state=progress,
        )
        assert rec is not None
        assert rec.content_id == "dim_orbit_beginner_v1"

    def test_returns_deferred_when_no_other_option(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=[
                "dim_orbit_beginner_v1",
                "dim_orbit_intermediate_v1",
            ],
            deferred_content_ids=["dim_orbit_foundation_v1"],
        )
        rec = get_next_curriculum_step(
            diagnosis_code=DiagnosisCode.DIM_ORBIT_VIOLATION,
            progress_state=progress,
        )
        assert rec is not None
        assert rec.content_id == "dim_orbit_foundation_v1"
        assert "Deferred" in rec.reason


class TestMarkContentCompleted:
    """Test mark_content_completed state updates."""

    def test_adds_content_to_completed(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=[],
        )
        new_progress = mark_content_completed(progress, "content_a")
        assert "content_a" in new_progress.completed_content_ids

    def test_returns_new_state_object(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=[],
        )
        new_progress = mark_content_completed(progress, "content_a")
        assert new_progress is not progress

    def test_original_state_unchanged(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=["existing"],
        )
        mark_content_completed(progress, "content_a")
        assert progress.completed_content_ids == ["existing"]

    def test_prevents_duplicate_completion(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=["content_a"],
        )
        new_progress = mark_content_completed(progress, "content_a")
        assert new_progress.completed_content_ids.count("content_a") == 1

    def test_removes_from_active(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=[],
            active_content_ids=["content_a", "content_b"],
        )
        new_progress = mark_content_completed(progress, "content_a")
        assert "content_a" not in new_progress.active_content_ids
        assert "content_b" in new_progress.active_content_ids

    def test_does_not_remove_from_deferred(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=[],
            deferred_content_ids=["content_a"],
        )
        new_progress = mark_content_completed(progress, "content_a")
        assert "content_a" in new_progress.completed_content_ids
        assert "content_a" in new_progress.deferred_content_ids

    def test_preserves_student_id(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student_123",
            completed_content_ids=[],
        )
        new_progress = mark_content_completed(progress, "content_a")
        assert new_progress.student_id == "test_student_123"

    def test_preserves_version(self) -> None:
        progress = CurriculumProgressState(
            student_id="test_student",
            completed_content_ids=[],
            version="v2.0",
        )
        new_progress = mark_content_completed(progress, "content_a")
        assert new_progress.version == "v2.0"
