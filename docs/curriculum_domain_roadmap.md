# Curriculum Domain Roadmap

Sprint 40: The skill-domain ladder for the composite coaching method.

## Overview

This document defines the curriculum **domain ladder** for Smart Guitar — the
ordered set of skill domains a player climbs on the way to full musicianship. It
is the curriculum-side view of the integrated, four-layer coaching method
defined in
[`sg-spec/docs/coaching_method_architecture.md`](../../sg-spec/docs/coaching_method_architecture.md).

Smart Guitar is one deliberate-practice navigation system. The domain ladder is
what the **Musicianship Learning** layer navigates toward over the long term.
Sprint 40 introduces no new runtime code, evaluators, or curriculum data — only
this roadmap.

## The Domain Ladder

Each layer is a prerequisite for the one above it. Lower layers are measurable
today; higher layers are future learning domains.

```
Layer 5: Improvisation / Audiation / Expression   (future)
Layer 4: Ear Training / Harmonic Function         (future)
Layer 3: Song Performance / Groove / Vocabulary   (future)
Layer 2: Chord Changes / Rhythm / Coordination
Layer 1: Timing / Pitch / Technique               (MVP foundation)
```

### Layer 1 — Foundations: Timing / Pitch / Technique

The measurable bedrock. These are evaluated deterministically today and feed the
practice queue. This is the MVP foundation of the whole ladder.

### Layer 2 — Coordination: Chord Changes / Rhythm / Coordination

Combining foundation skills under time pressure: clean chord changes, steady
rhythm, and left/right-hand coordination.

### Layer 3 — Performance: Song Performance / Groove / Vocabulary

Sustained, real-music execution. **Song performance** and groove act as
integration tests of the lower layers rather than isolated skills.

### Layer 4 — Hearing: Ear Training / Harmonic Function

The first dedicated musicianship-learning domain after MVP. **Ear training** and
recognizing harmonic function turn mechanical skill into musical understanding.

### Layer 5 — Expression: Improvisation / Audiation / Expression

The long-horizon goal: hearing music internally (audiation) and expressing it
freely through improvisation.

## Roadmap: MVP vs Future Learning Domains

| Domain layer | Status | Notes |
|--------------|--------|-------|
| Layer 1 Foundations | MVP | Measurable, in the queue today |
| Layer 2 Coordination | MVP-adjacent | Composes Layer 1 evidence |
| Layer 3 Performance | Future | Integration tests of the method |
| Layer 4 Hearing | Future | First post-MVP musicianship domain |
| Layer 5 Expression | Future | Long-horizon goal |

**Rhythm, song performance, and ear training are defined as future learning
domains.** They are roadmap targets, not Sprint 40 features. This preserves the
four-layer model without introducing new scope.

## Authority Note

Curriculum sequencing informs recommendations but does not command them.
**Teacher authority is preserved**: a teacher may reorder, skip, or override any
domain progression for a given student. See
[`sg-spec/docs/solo_practice_authority.md`](../../sg-spec/docs/solo_practice_authority.md).

## Related Documents

- [`sg-spec` Coaching Method Architecture](../../sg-spec/docs/coaching_method_architecture.md)
- [`sg-coach` Coaching Method Governance](../../sg-coach/docs/coaching_method_governance.md)
- [Curriculum Progression Governance](curriculum_progression_governance.md)
