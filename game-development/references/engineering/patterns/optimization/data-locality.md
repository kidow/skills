# Data Locality

**Use when** — A measured hot loop spends too much time traversing scattered actor data.

Separate frequently read fields from cold metadata. Iterate compact active data and keep stable IDs separate from moving storage indices. Record how removals update handles.

**Simpler alternative and cost** — Keep ordinary objects until profiling identifies the loop. Packing adds conversion, bookkeeping and potential stale-index bugs.

## Adapt to the project

- Godot — Profile packed arrays against a node-based implementation.
- Unity — Measure contiguous data processing against the existing component loop on the target.
- Web — Compare typed arrays and plain objects in a representative browser build.

## Migration and regression

Pack one field group. Compare matched actor counts, frame percentiles and memory. Delete a middle element and verify that saved IDs and targets still resolve.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). Record both the baseline and result under the same workload. See [selection](../selection.md) for engine references and [Robert Nystrom's Data Locality chapter](https://gameprogrammingpatterns.com/data-locality.html).
