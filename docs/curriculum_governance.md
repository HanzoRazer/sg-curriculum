# Curriculum Governance

Sprint 21: Curriculum extraction and canonical authority establishment.

## Purpose

`sg-curriculum` establishes pedagogical separation of concerns by extracting curriculum content from `sg-coach`. This separation is critical before introducing:

- Sequencing engines
- Adaptive curriculum routing
- Teacher-authored content
- AI-assisted curriculum systems

## Canonical Ownership

After Sprint 21, `sg-curriculum` exclusively owns:

- Drill definitions
- Curriculum references
- Lesson metadata
- Tags
- Difficulty metadata
- Pedagogical mappings

`sg-coach` remains a curriculum **consumer**, not a curriculum **owner**.

## Registry Structure

```python
DEFAULT_CURRICULUM_REGISTRY: Dict[DiagnosisCode, CurriculumReference]
```

Each `CurriculumReference` contains:

| Field | Type | Purpose |
|-------|------|---------|
| `content_id` | `str` | Unique identifier (immutable) |
| `title` | `str` | Human-readable title |
| `content_type` | `CurriculumContentType` | Type (drill, lesson, etc.) |
| `source` | `str` | Origin package |
| `diagnosis_code` | `DiagnosisCode` | Associated weakness |
| `difficulty` | `DrillDifficulty` | Skill level |
| `tags` | `list[str]` | Categorization tags |
| `params` | `dict` | Content-specific parameters |

## Lookup Rules

1. **get_curriculum_for_diagnosis(code)** → Returns list of references (deep copies)
2. **get_curriculum_by_content_id(id)** → Returns single reference or None (deep copy)
3. **list_curriculum_content()** → Returns all references sorted by difficulty, content_id

All lookups return **deep copies** to prevent registry mutation.

## Versioning

```python
CURRICULUM_VERSION = "0.1.0"
```

Version tracks curriculum evolution for compatibility. Major version changes indicate breaking changes to content IDs or structure.

## Mutation Rules

1. **Registry is read-only at runtime.** No dynamic registration.
2. **Content IDs are immutable.** Once assigned, never change.
3. **Consumers must copy before mutation.** Never mutate returned references.
4. **Registry changes require version bump.** Adding/removing content is a versioned change.

## Future Curriculum Sequencing

Sprint 21 does **not** introduce:

- Prerequisite graphs
- Progression trees
- Adaptive sequencing
- AI lesson generation
- Scheduling systems

These belong to future curriculum-engine work after the static foundation is established.

## Governance Rules

1. **sg-curriculum is canonical curriculum authority.**
2. **Curriculum content must remain deterministic.**
3. **Curriculum references are immutable templates.**
4. **Consumers must copy before mutation.**
5. **sg-coach must not embed curriculum content.**
6. **Curriculum sequencing is deferred.**

## Content ID Conventions

Format: `{topic}_{focus}_{level}_v{version}`

Examples:
- `diminished_orbit_navigation_foundation_v1`
- `timing_grid_alignment_foundation_v1`
- `single_note_accuracy_foundation_v1`
- `pitch_centering_foundation_v1`

## Source Attribution

All curriculum content has `source="sg-curriculum"` to indicate canonical ownership.

## Definition of Done

Sprint 21 is complete when:
- `sg-curriculum` repository exists
- Curriculum registry extracted
- Lookup helpers work
- `sg-coach` no longer embeds curriculum definitions
- Goal-driven assignments still pass
- Tests pass
- Docs committed
- Curriculum behavior unchanged
