# Curriculum Progression Governance

Sprint 22: Deterministic curriculum sequencing and progression tracking.

## Purpose

Sprint 22 evolves curriculum from "goal → drill" to "goal → curriculum pathway → next recommended step". This enables:

- Deterministic curriculum sequencing
- Prerequisite validation
- Progress state tracking
- Deferred content handling

The progression engine remains **deterministic** (not ML-based) and follows explicit prerequisite rules.

## Data Model

### ProgressionLevel

Curriculum difficulty tiers (independent of DrillDifficulty):

```python
class ProgressionLevel(str, Enum):
    foundation = "foundation"  # Foundational concepts
    beginner = "beginner"      # Early skill building
    intermediate = "intermediate"  # Skill consolidation
    advanced = "advanced"      # Mastery level
```

ProgressionLevel describes where content sits in a curriculum pathway. DrillDifficulty describes how hard a drill is to execute.

### CurriculumProgressionPath

Ordered path through curriculum for a diagnosis code:

```python
class CurriculumProgressionPath(BaseModel):
    diagnosis_code: str
    ordered_content_ids: list[str]  # Must match length
    progression_levels: list[ProgressionLevel]  # Must match length
```

### CurriculumProgressionNode

Graph node with prerequisites and next steps:

```python
class CurriculumProgressionNode(BaseModel):
    content_id: str
    diagnosis_code: str
    progression_level: ProgressionLevel
    prerequisites: list[CurriculumPrerequisite]
    next_content_ids: list[str]
    tags: list[str]
```

### CurriculumProgressState

Student progress tracking (in-memory, not persisted):

```python
class CurriculumProgressState(BaseModel):
    student_id: Optional[str] = None
    completed_content_ids: list[str] = []
    active_content_ids: list[str] = []
    deferred_content_ids: list[str] = []
```

### CurriculumRecommendation

Next-step recommendation output:

```python
class CurriculumRecommendation(BaseModel):
    content_id: str
    diagnosis_code: str
    progression_level: ProgressionLevel
    reason: str  # Free text explanation
    prerequisite_satisfied: bool = True
    recommended_next: bool = True
```

## Registry Structure

### Progression Registry

```python
DEFAULT_PROGRESSION_REGISTRY: Dict[str, CurriculumProgressionPath]
```

Keys are DiagnosisCode values. Current paths are single-item (foundation only) for existing curriculum entries.

### Progression Nodes

```python
DEFAULT_PROGRESSION_NODES: Dict[str, CurriculumProgressionNode]
```

Keys are content_id values. Current nodes have empty prerequisites (all foundation level).

## Lookup Rules

### get_progression_path(diagnosis_code)

Returns CurriculumProgressionPath or None. Deep copy.

### get_progression_node(content_id)

Returns CurriculumProgressionNode or None. Deep copy.

### get_next_curriculum_step(diagnosis_code, progress_state)

Algorithm:
1. Find progression path for diagnosis
2. First pass: find first incomplete, non-deferred content
3. Check prerequisite satisfaction
4. Return CurriculumRecommendation with `prerequisite_satisfied` and `recommended_next` flags
5. Second pass (if first fails): try deferred content
6. Return None if all completed

### mark_content_completed(progress_state, content_id)

Immutable update:
- Adds content_id to completed_content_ids (no duplicates)
- Removes from active_content_ids
- Does NOT remove from deferred_content_ids
- Returns new CurriculumProgressState

## Prerequisite Validation

Prerequisites are validated against `completed_content_ids` only:

```python
def _check_prerequisites_satisfied(node, completed_content_ids):
    for prereq in node.prerequisites:
        if prereq.required and prereq.content_id not in completed_content_ids:
            return False
    return True
```

Content in `active_content_ids` does NOT satisfy prerequisites. Only explicit completion counts.

## Deferred Content Semantics

Deferred content:
- Skipped in first pass through progression path
- Returned only when no other options remain
- Marked with reason "Deferred content (no other options available)"
- Not removed from deferred_content_ids when completed

Use case: student struggles with a topic, defers it, continues with other content, returns later.

## Progress State Ownership

`CurriculumProgressState` is an **in-memory** construct:
- Caller constructs from their own persistence layer
- sg-curriculum does not persist or materialize state
- Immutable update pattern (returns new state)

## Content ID Linkage

CurriculumReference.content_id (Sprint 21) and CurriculumProgressionNode.content_id (Sprint 22) must match for curriculum alignment.

## Governance Rules

1. **Progression paths are deterministic.** No randomization or ML-based selection.
2. **Prerequisite validation is explicit.** Only completed content satisfies prerequisites.
3. **Progress state is in-memory.** Caller handles persistence.
4. **Single-item paths are valid.** Don't create artificial content.
5. **Content IDs must match curriculum registry.** Progression nodes link to curriculum entries.
6. **Immutable update pattern.** mark_content_completed returns new state.
7. **Deep copies prevent registry mutation.** All lookups return copies.

## Consumer Responsibilities (sg-coach)

sg-coach must:
1. Construct CurriculumProgressState from its persistence layer
2. Call get_next_curriculum_step() for recommendations
3. Call mark_content_completed() when student completes content
4. Store the returned state
5. Handle prerequisite_satisfied=False cases (warn student or allow skip)

## Version Compatibility

Sprint 22 is additive. All Sprint 21 APIs continue to work unchanged.

New exports:
- DEFAULT_PROGRESSION_REGISTRY
- DEFAULT_PROGRESSION_NODES
- get_progression_path
- get_progression_node
- get_next_curriculum_step
- mark_content_completed
- progression_levels

## Definition of Done

Sprint 22 is complete when:
- Progression schemas defined in sg-spec
- Progression registry with single-item paths
- Progression nodes with empty prerequisites
- Lookup helpers work with multi-step test paths
- sg-coach wrapper builds recommendations
- Tests pass (including multi-step traversal tests)
- Docs committed
- Sprint 21 behavior unchanged
