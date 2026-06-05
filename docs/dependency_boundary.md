# Dependency Boundary

Sprint 41: canonical dependency direction for the Smart Guitar Python packages.

## The dependency direction (one way only)

```
sg-spec            (contracts + canonical music vocabulary)
   ▲
sg-curriculum      (curriculum + progression content)
   ▲
sg-coach           (deterministic coaching runtime)
```

- **sg-curriculum → sg-spec.** sg-curriculum depends on sg-spec for schema
  definitions and the canonical music vocabulary. It must not import from
  sg-coach.
- **sg-coach → sg-curriculum.** sg-coach depends on sg-curriculum for curriculum
  content (and transitively on sg-spec). sg-curriculum must never import sg-coach.

There are **no cycles**. The arrow points only toward more-canonical packages.

## What sg-curriculum may import

- `sg_spec.*` — schemas and `sg_spec.music` vocabulary.
- The Python standard library and declared third-party dependencies.

## What sg-curriculum must NOT import

- `sg_coach.*` — would invert the dependency direction.
- `shared.*`, `zone_tritone`, or anything from `string_master` — the legacy
  monorepo is not a dependency of any sg-* package. The canonical music
  vocabulary lives in `sg_spec.music`
  (see sg-spec `docs/music_vocabulary_authority.md`).

## Install order

Because the arrows point upward, install from the top down:

```bash
pip install -e ../sg-spec
pip install -e ../sg-curriculum
pip install -e ../sg-coach   # in the sg-coach repo
```

## Verification

sg-curriculum carries no hidden imports of `shared`, `zone_tritone`, or
`string_master`; its suite runs against only `sg_spec` + declared dependencies.
The cross-repo runner (`smart-guitar-dev/scripts/run_all_tests`) exercises the
packages in this dependency order: sg-spec → sg-curriculum → sg-coach.

## Related

- sg-spec `docs/music_vocabulary_authority.md`
- sg-coach `docs/coaching_method_governance.md`
