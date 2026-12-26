# Flyweight

**Use when** — Thousands of forests or repeated enemy skins duplicate texture and material data.

Split immutable shared assets from position, tint and health. Key the shared data by stable variant ID. Keep the cache alive only for the owning level or session.

**Simpler alternative and cost** — Use engine sharing first. Unique mutable materials need isolation. Extra lookups and pinned textures may cost more than duplication.

## Adapt to the project

- Godot — Share a Resource and store damage on each node.
- Unity — Use a shared mesh and material with instance data for local variation.
- Web — Share an atlas and keep per-instance transforms in arrays.

## Migration and regression

Share one tree family. Damage or tint one instance and verify its neighbors. Compare memory and draw costs at equal density and check unload.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's Flyweight chapter](https://gameprogrammingpatterns.com/flyweight.html).
