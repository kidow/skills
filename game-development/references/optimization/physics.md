# Physics simulation

## Isolate

Measure fixed steps per frame, broad-phase pairs, active contacts, queries and solver costs. Identify catch-up loops after stalls.

## Test one intervention

Exclude impossible interactions using a collision matrix. Batch queries and let inactive bodies sleep when valid. Prototype collider simplification separately.

## Verify

Compare high-speed crossings, slopes, stacked bodies, trigger order and replay after a long frame. Treat timestep or collision changes as gameplay-sensitive. Compare [matched runs](regression.md) and report tradeoffs.
