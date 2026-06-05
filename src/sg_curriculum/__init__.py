"""
sg-curriculum — Smart Guitar Curriculum (canonical curriculum authority).

Sprint 21: Extracted from sg-coach to establish pedagogical separation.
Sprint 22: Added curriculum progression engine.

This package is the canonical source for:
- drill definitions
- curriculum references
- lesson metadata
- difficulty metadata
- pedagogical mappings
- curriculum progression paths
- prerequisite routing

Usage:
    from sg_curriculum import (
        # Curriculum content (Sprint 21)
        DEFAULT_CURRICULUM_REGISTRY,
        get_curriculum_for_diagnosis,
        get_curriculum_by_content_id,
        list_curriculum_content,
        curriculum_tags,
        curriculum_difficulties,
        CURRICULUM_VERSION,
        # Curriculum progression (Sprint 22)
        DEFAULT_PROGRESSION_REGISTRY,
        DEFAULT_PROGRESSION_NODES,
        get_progression_path,
        get_progression_node,
        get_next_curriculum_step,
        mark_content_completed,
        progression_levels,
    )

Ownership: sg-curriculum is the canonical curriculum authority.
Consumers (sg-coach) must import from here, not embed curriculum content.
"""

from .version import CURRICULUM_VERSION
from .curriculum_registry import DEFAULT_CURRICULUM_REGISTRY
from .lookup import (
    get_curriculum_for_diagnosis,
    get_curriculum_by_content_id,
    list_curriculum_content,
)
from .metadata import (
    curriculum_tags,
    curriculum_difficulties,
    progression_levels,
)
from .progression_registry import DEFAULT_PROGRESSION_REGISTRY
from .progression_nodes import DEFAULT_PROGRESSION_NODES
from .progression_lookup import (
    get_progression_path,
    get_progression_node,
    get_next_curriculum_step,
    mark_content_completed,
)


__all__ = [
    # Version
    "CURRICULUM_VERSION",
    # Curriculum content (Sprint 21)
    "DEFAULT_CURRICULUM_REGISTRY",
    "get_curriculum_for_diagnosis",
    "get_curriculum_by_content_id",
    "list_curriculum_content",
    "curriculum_tags",
    "curriculum_difficulties",
    # Curriculum progression (Sprint 22)
    "DEFAULT_PROGRESSION_REGISTRY",
    "DEFAULT_PROGRESSION_NODES",
    "get_progression_path",
    "get_progression_node",
    "get_next_curriculum_step",
    "mark_content_completed",
    "progression_levels",
]
