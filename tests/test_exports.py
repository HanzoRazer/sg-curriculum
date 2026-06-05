"""
Tests for sg-curriculum exports.

Sprint 21: Validate package-level exports.
Sprint 22: Added progression exports.
"""
import pytest


class TestPackageExports:
    """Tests for package exports."""

    def test_curriculum_version_exported(self):
        from sg_curriculum import CURRICULUM_VERSION
        assert CURRICULUM_VERSION == "0.2.0"

    def test_registry_exported(self):
        from sg_curriculum import DEFAULT_CURRICULUM_REGISTRY
        assert DEFAULT_CURRICULUM_REGISTRY is not None

    def test_lookup_functions_exported(self):
        from sg_curriculum import (
            get_curriculum_for_diagnosis,
            get_curriculum_by_content_id,
            list_curriculum_content,
        )
        assert callable(get_curriculum_for_diagnosis)
        assert callable(get_curriculum_by_content_id)
        assert callable(list_curriculum_content)

    def test_metadata_functions_exported(self):
        from sg_curriculum import (
            curriculum_tags,
            curriculum_difficulties,
        )
        assert callable(curriculum_tags)
        assert callable(curriculum_difficulties)

    def test_progression_registry_exported(self):
        from sg_curriculum import (
            DEFAULT_PROGRESSION_REGISTRY,
            DEFAULT_PROGRESSION_NODES,
        )
        assert DEFAULT_PROGRESSION_REGISTRY is not None
        assert DEFAULT_PROGRESSION_NODES is not None

    def test_progression_functions_exported(self):
        from sg_curriculum import (
            get_progression_path,
            get_progression_node,
            get_next_curriculum_step,
            mark_content_completed,
            progression_levels,
        )
        assert callable(get_progression_path)
        assert callable(get_progression_node)
        assert callable(get_next_curriculum_step)
        assert callable(mark_content_completed)
        assert callable(progression_levels)

    def test_all_exports_in_all(self):
        import sg_curriculum

        expected = [
            # Sprint 21
            "CURRICULUM_VERSION",
            "DEFAULT_CURRICULUM_REGISTRY",
            "get_curriculum_for_diagnosis",
            "get_curriculum_by_content_id",
            "list_curriculum_content",
            "curriculum_tags",
            "curriculum_difficulties",
            # Sprint 22
            "DEFAULT_PROGRESSION_REGISTRY",
            "DEFAULT_PROGRESSION_NODES",
            "get_progression_path",
            "get_progression_node",
            "get_next_curriculum_step",
            "mark_content_completed",
            "progression_levels",
        ]

        for name in expected:
            assert name in sg_curriculum.__all__
