# Keep action responsive under delay

Measure the player-visible path from input to local feedback, authoritative decision and remote presentation. Use one contested action under the same conditions on both sides. [Riot's VALORANT netcode analysis](https://www.riotgames.com/en/news/peeking-valorants-netcode) separates movement divergence, hit registration and the advantage of moving into view.

## Choose by interaction

- Turn-based decisions can show a pending state until the current turn revision commits. Local menu movement remains immediate.
- For a remote character, sample between timestamped states using a short buffer tuned to measured jitter. Cap extrapolation and explicitly reset the buffer after teleport, respawn or a new round.
- For a locally controlled character, store input, step and predicted state. On correction restore the authoritative state at the acknowledged step, discard acknowledged commands, then replay the remaining commands. Smooth small visual errors separately from collision. Reconcile a rejected pickup by restoring the hand and hint together.
- Deterministic lockstep waits for required commands per step. Test whether the slowest peer stalls the group. Rollback can predict missing commands and resimulate from earlier saved states. Validate repeatable simulation, memory and worst-case replay time before adopting it.

Use stable event IDs to prevent replay from duplicating sounds, particles or grants. Test replays with collisions involving moving objects. [Unity's partial snapshot examples](https://docs.unity.cn/Packages/com.unity.netcode%401.5/manual/prediction-details.html) illustrate how interacting objects can be at different simulation times.

## Verify

Repeat a turn around a corner, a pickup and an impact under stable delay and burst jitter. Compare prediction enabled and disabled. Record response delay, corrections per minute, peak correction distance, maximum replay work per frame and the two players' perceptions. If correcting movement improves speed but obscures legitimate misses, revisit the [fairness policy](fairness.md).
