"""
Tests for Curriculum Metadata.

Sprint 21: Curriculum metadata helper validation.
"""
import pytest

from sg_spec.schemas.drill_resolution import DrillDifficulty

from sg_curriculum import (
    curriculum_tags,
    curriculum_difficulties,
)


class TestCurriculumTags:
    """Tests for curriculum_tags."""

    def test_returns_set(self):
        result = curriculum_tags()
        assert isinstance(result, set)

    def test_returns_non_empty(self):
        result = curriculum_tags()
        assert len(result) > 0

    def test_contains_expected_tags(self):
        result = curriculum_tags()
        assert "diminished" in result
        assert "harmony" in result
        assert "foundation" in result
        assert "timing" in result
        assert "grid" in result
        assert "pitch" in result
        assert "accuracy" in result
        assert "intonation" in result

    def test_all_elements_are_strings(self):
        result = curriculum_tags()
        for tag in result:
            assert isinstance(tag, str)

    def test_deterministic(self):
        result1 = curriculum_tags()
        result2 = curriculum_tags()
        assert result1 == result2


class TestCurriculumDifficulties:
    """Tests for curriculum_difficulties."""

    def test_returns_set(self):
        result = curriculum_difficulties()
        assert isinstance(result, set)

    def test_returns_non_empty(self):
        result = curriculum_difficulties()
        assert len(result) > 0

    def test_contains_beginner(self):
        result = curriculum_difficulties()
        assert DrillDifficulty.beginner in result

    def test_all_elements_are_drill_difficulty(self):
        result = curriculum_difficulties()
        for diff in result:
            assert isinstance(diff, DrillDifficulty)

    def test_deterministic(self):
        result1 = curriculum_difficulties()
        result2 = curriculum_difficulties()
        assert result1 == result2

    def test_current_content_is_beginner_only(self):
        result = curriculum_difficulties()
        # Current registry only has beginner content
        assert result == {DrillDifficulty.beginner}
