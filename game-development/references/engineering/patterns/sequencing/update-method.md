# Update Method

**Use when** — Many enemies or projectiles need to advance independently without blocking a frame.

Advance each live item one bounded step. Store progress on the instance. Queue additions and removals for a named boundary. Define whether a new spawn may act this tick.

**Simpler alternative and cost** — Use event-driven wakeups for dormant objects. Per-frame dispatch and order-sensitive reads add cost and subtle bias.

## Adapt to the project

- Godot — Use processing on active nodes and defer structural edits until a safe boundary.
- Unity — Compare enabled callbacks with a measured active-list scheduler.
- Web — Iterate a stable active list and apply pending changes after the tick.

## Migration and regression

Migrate a single enemy class. Kill the current and next actor, spawn a replacement, pause and resume. Verify no skipped or double steps.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's Update Method chapter](https://gameprogrammingpatterns.com/update-method.html).
