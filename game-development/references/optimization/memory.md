# Memory and garbage collection

## Isolate

Sample live objects, allocation rate, retained heap, native resources and GPU residency after warmup, repeated reloads and idle cleanup. Compare retention paths.

## Test one intervention

Release scene listeners, callbacks, handles and unused references. Reuse short-lived buffers. Pool only measured churn, with a cap, reset contract and disposal path.

## Verify

Force pool exhaustion and reuse after cancellation. Check stale state, peak memory and return to steady state. Distinguish reserved capacity from live growth. Compare [matched runs](regression.md) and report tradeoffs.
