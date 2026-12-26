# Component

**Use when** — Enemies, traps and props share damage or movement behavior but have different combinations.

Extract one cohesive capability. List required dependencies, who owns each writable field and when components initialize, run and release resources. Keep orchestration visible.

**Simpler alternative and cost** — A plain object suits a small actor. Fine-grained components can scatter ownership, increase call overhead and create circular setup.

## Adapt to the project

- Godot — Compose child nodes with explicit dependencies supplied by the scene root.
- Unity — Give focused components serialized references and verify construction order.
- Web — Compose functions around a per-entity record or use a measured system loop.

## Migration and regression

Extract damage first. Test a destructible prop and an enemy with the same hit trace. Remove a dependency, disable the actor and check repeated scene entry.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's Component chapter](https://gameprogrammingpatterns.com/component.html).
