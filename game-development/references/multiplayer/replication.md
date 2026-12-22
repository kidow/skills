# Decide what each participant receives

For each replicated field record its writer, legal readers, update trigger, rate cap, units, precision, ordering key, expiry and rejoin source. Start with complete state for a tiny scene. Introduce deltas or spatial filtering only when the measured traffic warrants it.

| Example | Persistent truth | Recipient and timing |
| --- | --- | --- |
| Hiding character | Pose, approved surface selection and reveal expiry | Relevant viewers receive the visual parameters needed for the scene. Keep private role labels out of opponent data |
| Moving cargo | Stable item ID, holder or world pose, ownership revision | Commit pickup and drop once, then synchronize the new parent before applying motion |
| Procedural co-op room | Generator version, seed, doors, consumed loot and hazards | Send the seed only where disclosure is allowed. Include changes since generation and reconcile divergence |
| Team objective | Target, total, remaining time and completion revision | Eligible members receive the current result. Celebration triggers once for live observers |

Use [Epic's actor relevancy model](https://dev.epicgames.com/documentation/en-us/unreal-engine/actor-relevancy-in-unreal-engine) to reason about per-connection visibility. Check access rights before proximity. When visibility ends, clear markers, cached poses and pending effects. When it resumes, initialize a fresh baseline.

## Recover a joining player

1. Tag snapshots with session generation and simulation step. Buffer later changes during initialization. Resolve parent relationships before interpolating children.
2. Apply each newer revision once, including removals. Reject messages from the previous round. Request a fresh baseline on a missing dependency or gap.
3. Restore durable effects such as an active alarm. Suppress historical one-shot sounds, notifications and reward calls.
4. Join after a door opens, disconnect during a handoff and return after the item leaves the world. Compare the authority and both clients by stable ID, owner and revision. Verify no duplication, stale marker or private clue in the wrong view.

For motion samples continue with [prediction](prediction.md). For local play use the same visibility rules per camera without serializing a network snapshot.
