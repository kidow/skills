# Save cost and integrity

## Isolate

Trace snapshot creation, serialization, compression, durable write and cloud synchronization separately on a large returning save.

## Test one intervention

Capture consistent state before asynchronous work. Coalesce redundant requests without losing required checkpoints. Use versioned writes and recoverable replacement appropriate to the storage backend.

## Verify

Interrupt each step using disposable saves. Verify old-save migration, low storage, out-of-order completion and [recovery](../testing/save-recovery.md). Compare [matched runs](regression.md) and report tradeoffs.
