# Singleton

**Use when** — One platform session or device must have a unique owner. Global access can conceal dependencies between tests or sessions.

First separate lifetime from reachability. Create a single instance at the composition root, pass narrow interfaces explicitly, and define shutdown and test replacement.

**Simpler alternative and cost** — Prefer a scene-owned instance for game state. Global mutable scores, inventories and current players leak across retries or local players.

## Adapt to the project

- Godot — Reserve an autoload for a genuine process lifetime and reset session data explicitly.
- Unity — Keep a bootstrap-owned service and detect duplicated persistent roots on scene load.
- Web — Create a service per application instance and pass it to the game factory.

## Migration and regression

Remove one global reader at a time. Run two sessions in sequence and two players side by side. Verify one initialization, one shutdown and isolated state.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's Singleton chapter](https://gameprogrammingpatterns.com/singleton.html).
