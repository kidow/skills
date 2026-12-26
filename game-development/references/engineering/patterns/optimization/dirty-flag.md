# Dirty Flag

**Use when** — Repeated changes trigger expensive inventory, path or transform recalculation before anyone reads the result.

Mark derived data invalid at every writer. Refresh once before the next required read. Track dependent revisions and invalidate on load, reparenting and reset.

**Simpler alternative and cost** — Prefer immediate recomputation for cheap or constantly read data. Deferred work may create a spike when many entries become visible.

## Adapt to the project

- Godot — Invalidate through setters and rebuild at the appropriate scene boundary.
- Unity — Centralize writes behind methods and refresh once before presentation.
- Web — Use explicit revisions on cached selectors and compare against fresh results.

## Migration and regression

Cache one derived value. Compare against eager calculation after grouped edits, undo and load. Measure recompute count and worst first-read cost.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). Record both the baseline and result under the same workload. See [selection](../selection.md) for engine references and [Robert Nystrom's Dirty Flag chapter](https://gameprogrammingpatterns.com/dirty-flag.html).
