# Custom engine multiplayer

Use this path when the [game's multiplayer requirements](../index.md) need an explicit protocol. Choose a maintained transport library that fits target platforms. Keep serialization, transport, simulation and presentation independently testable.

## Start with a repeatable exchange

- Define protocol and content versions, round ID, stable entity IDs, tick, input sequence, command and payload limits. Reject incompatible joins before mutation. Ignore commands from prior rounds.
- Run authoritative movement on a bounded simulation clock. Record overload when catch-up exceeds its budget. Use [Glenn Fiedler's timestep analysis](https://gafferongames.com/post/fix_your_timestep/) to select a step and measure spare capacity.
- Exercise two clients moving toward a pickup. Send the intent with an action ID. Resolve the winner once. Return the revision, accepted result and last processed input. A reconnect starts from a complete snapshot plus newer events.
- For fast local movement, restore the confirmed state and replay unacknowledged inputs as described in [Gabriel Gambetta's reconciliation example](https://www.gabrielgambetta.com/client-side-prediction-server-reconciliation.html). Keep one-shot effects out of replay. For other players, compare jitter against the visual delay introduced by [snapshot interpolation](https://gafferongames.com/post/snapshot_interpolation/). Turn-based actions can use a simpler ordered revision check.

## Acceptance

Replay a scripted trace in memory with duplicates, loss and reordering. Assert one pickup owner, one reward, no stale movement after respawn and a bounded resync time. Compare canonical gameplay fields at a common revision. Then repeat over the actual transport with separate processes. Record [server time, queue delay and payload cost](../../optimization/networking.md) separately. A deterministic simulation claim also needs reproducible replay on the supported target platforms.
