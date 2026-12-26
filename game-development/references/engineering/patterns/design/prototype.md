# Prototype

**Use when** — New waves spawn a configured enemy with a specific equipment and behavior setup.

Instantiate a clean prototype, clone owned mutable collections, share immutable definitions and assign fresh runtime IDs. Explicitly initialize timers, references and subscriptions.

**Simpler alternative and cost** — Prefer a constructor and data record for a simple object. Deep copying scene graphs can duplicate expensive resources or retain stale links.

## Adapt to the project

- Godot — Instantiate a PackedScene and audit which subresources are shared.
- Unity — Instantiate a configured prefab and reset instance-specific state.
- Web — Clone plain data and create fresh handlers, rendering objects and IDs.

## Migration and regression

Replace one factory branch. Spawn two siblings, change one inventory, destroy it and verify the other and the original remain unchanged.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's Prototype chapter](https://gameprogrammingpatterns.com/prototype.html).
