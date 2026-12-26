# Object Pool

**Use when** — Profiling shows stalls from repeatedly creating and releasing short-lived effects or projectiles.

Size from measured concurrency. Define acquire, reset, release and full-pool behavior. Clear timers, velocity, subscriptions, references and prior generation callbacks. Separate cosmetic and authoritative budgets.

**Simpler alternative and cost** — Avoid reserving large idle pools when allocation is cheap. Dropping an attack when a cosmetic pool fills changes game rules.

## Adapt to the project

- Godot — Reset processing, collision and signal connections when parking and restoring nodes.
- Unity — Reset state on rent and return and validate ownership before release.
- Web — Use an explicit free list and clear retained references on release.

## Migration and regression

Pool one projectile. Exhaust capacity, release twice and reuse immediately. Verify no old hit or timer and measure allocation spikes, peak occupancy and retained memory.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). Record both the baseline and result under the same workload. See [selection](../selection.md) for engine references and [Robert Nystrom's Object Pool chapter](https://gameprogrammingpatterns.com/object-pool.html).
