# sg-curriculum

Smart Guitar Curriculum — canonical curriculum and drill content definitions.

## Overview

`sg-curriculum` is the canonical source for all curriculum content in the Smart Guitar platform. It provides:

- Drill definitions
- Curriculum references
- Difficulty metadata
- Pedagogical mappings

## Relationship to Other Packages

```
sg-spec          → canonical contracts (schemas)
sg-curriculum    → canonical curriculum content (this package)
sg-coach         → coaching/runtime/orchestration
```

`sg-curriculum` depends on `sg-spec` for schema definitions.
`sg-coach` depends on `sg-curriculum` for curriculum content.

## Installation

```bash
pip install sg-curriculum
```

Or for development:

```bash
pip install -e ".[dev]"
```

## Usage

### Lookup by Diagnosis Code

```python
from sg_spec.schemas.adaptive_feedback import DiagnosisCode
from sg_curriculum import get_curriculum_for_diagnosis

refs = get_curriculum_for_diagnosis(DiagnosisCode.DIM_ORBIT_VIOLATION)
for ref in refs:
    print(f"{ref.content_id}: {ref.title}")
```

### Lookup by Content ID

```python
from sg_curriculum import get_curriculum_by_content_id

ref = get_curriculum_by_content_id("diminished_orbit_navigation_foundation_v1")
if ref:
    print(f"Found: {ref.title}")
```

### List All Content

```python
from sg_curriculum import list_curriculum_content

for ref in list_curriculum_content():
    print(f"{ref.content_id} ({ref.difficulty.value})")
```

### Metadata Introspection

```python
from sg_curriculum import curriculum_tags, curriculum_difficulties

print("Tags:", curriculum_tags())
print("Difficulties:", curriculum_difficulties())
```

## Versioning

```python
from sg_curriculum import CURRICULUM_VERSION

print(f"Curriculum version: {CURRICULUM_VERSION}")
```

## Core Rules

1. `sg-curriculum` is the canonical curriculum authority
2. Curriculum content is deterministic
3. Curriculum references are immutable templates
4. Consumers must copy before mutation
5. `sg-coach` must not embed curriculum content

## Future Work

- Prerequisite graphs
- Progression trees
- Adaptive sequencing
- Teacher-authored content
