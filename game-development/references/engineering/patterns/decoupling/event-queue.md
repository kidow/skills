# Event Queue

**Use when** — An explosion emits many sound requests or delayed notifications must cross update phases.

Record immutable facts including ID, source generation and tick. Bound the queue, specify drain phase, priority and overflow. Coalesce cosmetic duplicates only. Guard against feedback and old sessions.

**Simpler alternative and cost** — Use a direct call for a decision needed now. A queue adds latency, backlog and stale references. Never silently discard rewards to save sound channels.

## Adapt to the project

- Godot — Drain a scene-owned list in a named phase. Use signals after the decision.
- Unity — Flush a bounded event list from the designated update owner.
- Web — Batch payloads in a tick-owned queue and drain a snapshot to avoid recursive work.

## Migration and regression

Queue one sound family. Burst identical hits, destroy the emitter, restart before drain and compare reward count with audio count. Measure peak depth and oldest age.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's Event Queue chapter](https://gameprogrammingpatterns.com/event-queue.html).
