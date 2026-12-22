# Session transitions and recovery

Use one canonical transition record per match. Define the initiating actor, authority, preconditions, next revision, receipt, timeout and player-visible recovery for every transition. Keep lobby membership, connection, spawned avatar and reward eligibility separate.

| Transition | Invariant | Failure drill |
| --- | --- | --- |
| Joined to ready | One active seat per participant under the current roster revision | Repeated invite and platform account switch |
| Ready to loading | One build, ruleset, seed and role assignment per round | Cancel as the host starts |
| Loading to active | Enter once after the chosen sync barrier | Slowest device exceeds the deadline |
| Active to interrupted | [Pause](../screens/pause/multiplayer.md) and [device suspension](platforms/mobile.md) obey agreed time rules | Lose focus during danger |
| Interrupted to restored | Restore the seat, permitted view and acknowledged inventory revision | Old client returns after a replacement has entered |
| End to settled | Commit each eligible result once with match and award IDs | Retry after losing the receipt |
| Settled to rematch or closed | Clear old timers, objects, readiness and private data | A late packet from the previous match arrives |

For [shared state](replication.md), define the snapshot revision, events newer than it and what the reconnecting player must discard. Never replay an already acknowledged reward. Decide whether a dropped item remains in the world, is returned or moves to escrow. Run simultaneous pickup and departure in both orders.

For host loss choose one supported outcome. End with disclosed compensation, return to an agreed checkpoint, or migrate. Migration requires a trusted successor, a transferable checkpoint, a new authority epoch, client rebind and rejection of the former host's stale writes. Rehearse loss just before settlement. Document a fallback if no eligible successor exists. A graceful quit and a killed process must both have a defined result.

For asynchronous play use ordered revisions, expiry, stale-turn rejection and conflict recovery in place of a continuous connection. Record the player sees a rejected late action without losing an accepted one.
