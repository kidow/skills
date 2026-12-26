# Subclass Sandbox

**Use when** — Character powers repeat setup and cleanup while each ability needs a different sequence of game actions.

Give each ability a narrow vocabulary such as spend, target and apply. A common runner validates costs and controls cancellation. Keep world writes behind the owner.

**Simpler alternative and cost** — Prefer composition when abilities mix freely. A large base class ties unrelated abilities to every change and makes rollback difficult.

## Adapt to the project

- Godot — Pass a scoped ability context to scripts or Resources.
- Unity — Use a small ability interface with a shared executor and explicit actor context.
- Web — Pass a restricted action object into each handler.

## Migration and regression

Port two contrasting abilities. Trace costs, cancel at each phase and test invalid targets and repeated casts. Check for leaked effects or double refunds.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's Subclass Sandbox chapter](https://gameprogrammingpatterns.com/subclass-sandbox.html).
