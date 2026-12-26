# Type Object

**Use when** — A growing enemy or equipment catalog creates a subclass for every small stat variation.

Keep immutable definitions keyed by stable IDs. Instances own changing health and cooldowns. Choose a documented strategy for genuinely different behavior and migrate saved IDs.

**Simpler alternative and cost** — Leave rare bespoke behavior in code. Excessive flags turn a data table into an implicit programming language.

## Adapt to the project

- Godot — Reference a typed Resource and store current values on the instance.
- Unity — Use ScriptableObject definitions with separate per-run records.
- Web — Validate JSON at import and keep definitions separate from mutable entity data.

## Migration and regression

Migrate two similar variants. Reject duplicate and missing IDs, verify independent damage and compare old saves after a definition rename.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's Type Object chapter](https://gameprogrammingpatterns.com/type-object.html).
