# Spatial Partition

**Use when** — Many nearby-target or collision queries make full scans expensive.

Pick a cell size from query radius and density. Update membership on motion, teleport and removal. Deduplicate multi-cell candidates and run the exact gameplay test on survivors.

**Simpler alternative and cost** — Try engine physics queries first. A custom grid can be slower with few objects or dense clusters. A broad-phase hit alone cannot award damage.

## Adapt to the project

- Godot — Compare physics space queries against a level-owned grid.
- Unity — Benchmark layer-filtered physics queries before building another index.
- Web — Bucket IDs by floored coordinates and compare candidate sets with a slow reference.

## Migration and regression

Index one query and compare with brute force for randomized positions, boundaries, negative coordinates and a dense wave. Measure query plus maintenance time.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). Record both the baseline and result under the same workload. See [selection](../selection.md) for engine references and [Robert Nystrom's Spatial Partition chapter](https://gameprogrammingpatterns.com/spatial-partition.html).
