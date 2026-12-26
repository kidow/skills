# Double Buffer

**Use when** — Simultaneous tactics or a cellular simulation changes its answer when iteration order changes.

Read a stable current snapshot, write the next snapshot and swap only after every writer finishes. Define conflict resolution when two actors claim a cell.

**Simpler alternative and cost** — Avoid a second full copy for intentionally sequential turns. Extra storage, copying and stale references can outweigh the benefit.

## Adapt to the project

- Godot — Swap two packed arrays after the simulation phase.
- Unity — Use separate read and write buffers and complete writers before swapping.
- Web — Swap typed-array references after stepping the entire board.

## Migration and regression

Buffer one grid. Reverse iteration order, test a contested destination and compare the next state. Measure copy cost and check that readers never see partial writes.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's Double Buffer chapter](https://gameprogrammingpatterns.com/double-buffer.html).
