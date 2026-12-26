# Game Loop

**Use when** — Movement, cooldowns or replay change with refresh rate, stalls or pause.

Keep one simulation clock. Buffer input edges, step at the required cadence, limit catch-up and interpolate only presentation. Specify pause, resume and offline policies separately.

**Simpler alternative and cost** — Use engine scheduling unless a rule requires a separate tick. A second loop can double-step physics or hide input latency.

## Adapt to the project

- Godot — Read input once and use _physics_process for fixed physics and _process for visuals.
- Unity — Distinguish Update input sampling from FixedUpdate physics and presentation timing.
- Web — Use requestAnimationFrame timestamps with a bounded accumulator and reset the time origin on resume.

## Migration and regression

Move one timer first. Replay the same inputs at different display rates and through a long stall. Compare state, one-shot counts and time after resume.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's Game Loop chapter](https://gameprogrammingpatterns.com/game-loop.html).
