# Command

**Use when** — Player, AI and replay should issue the same action. A tactics game needs undo without reverse-engineering every input device.

Turn input into an intent with actor ID, target, turn and sequence. Validate at execution. Store the actual effects needed for undo, including resource costs and changed RNG state. Replay from a known initial state.

**Simpler alternative and cost** — Keep a direct call for a single immediate action. Histories cost memory and replay formats need versioning.

## Adapt to the project

- Godot — Map InputMap actions to a small intent record consumed on a simulation tick.
- Unity — Translate actions to plain value records and validate in the turn owner.
- Web — Normalize keyboard and touch to intents before stepping a pure reducer.

## Migration and regression

Convert one move first. Replay a captured match twice, compare state per turn, undo and redo, and reject a duplicate or late move without spending twice.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's Command chapter](https://gameprogrammingpatterns.com/command.html).
