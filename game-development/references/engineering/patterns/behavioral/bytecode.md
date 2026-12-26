# Bytecode

**Use when** — Designers need many combinations of spell effects with bounded, repeatable execution.

Start with typed actions. If composition demands it, define a small instruction set with operand checks, bounded work, versioned data and an execution trace. Expose only game operations.

**Simpler alternative and cost** — Prefer an engine timeline or data table for short fixed sequences. A custom interpreter imposes tooling, debugging and migration costs.

## Adapt to the project

- Godot — Represent actions in validated Resources and evaluate them in a game-owned runner.
- Unity — Compile authored action lists into a validated runtime representation.
- Web — Parse a versioned data format and dispatch through an allowlisted table without evaluating text.

## Migration and regression

Port one spell and compare each effect with the original. Reject unknown instructions and exhausted budgets safely. Verify cancellation refunds exactly once.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's Bytecode chapter](https://gameprogrammingpatterns.com/bytecode.html).
