# Multiplayer test ladder

Read the [shared-session assertions](../testing/multiplayer.md). Keep a compact matrix of failure classes, not a growing script per change. Reuse deterministic fixtures. Scripts may drive separate clients or local seats. Never report bots, recorded input or one person operating multiple controllers as a group playtest.

## 1. Test the first shared decision

Use the minimum viable group and one representative interaction. Include the essential cue. For hide and seek switch roles and compare both players' views of discovery. For a salvage mission let a divided team choose between returning and risking another trip. Observe who called the decision, whether each player contributed and why they replayed or stopped.

Before confirming the core appeal run at least one session with real people playing together. Aim for enough participants to exercise the actual social premise. Ask each what was fun, confusing and worth retrying before discussing as a group. Record count, roles, disagreement and next decision without names. Reuse the owner's play session if it meets these conditions. [Ghost Town Games](https://blog.playstation.com/archive/2016/02/29/chaotic-co-op-cooking-game-overcooked-announced-for-ps4/) tested a quick Overcooked prototype with friends, watching how people divided tasks. If people are unavailable, keep the decision open and continue independent work. Do not recruit, invite or send builds without permission.

## 2. Repeat routine checks automatically

1. Launch isolated profiles with deterministic map seed, protocol, build and assigned roles. Use a test-only service or local transport. For a couch game assign distinct devices and profile slots.
2. Script a shared action, a simultaneous conflict and a recovery. Log match revision, input step, observed outcome at each seat, authoritative outcome, reconnect time and count of grants. Include ordering and known differences in the private views. Compare shared invariants after convergence, never demand identical hidden state.
3. Drive one ordinary round, an alternate choice and a failure. Restore fixtures and confirm no carried input, microphone state, stale ready flag or second award. Stop only the test instances created by this run. A same-process editor session can isolate defects quickly. [Epic's multiplayer options](https://dev.epicgames.com/documentation/en-us/unreal-engine/play-in-editor-multiplayer-options-in-unreal-engine) explain why it cannot establish deployment behavior.
4. For each change rerun the affected automated case and a short relevant play path. Preserve detailed traces and synchronized, labeled captures at failures and milestones. Keep the latest useful summary per test. Update the [offline report](records.md) and regenerate the dashboard.

## 3. Exercise boundaries before shipping

| Axis | Vary | Look for |
| --- | --- | --- |
| Population | Minimum, normal and maximum seats, odd teams, one early exit | Deadlocks, idle players, dominance and match length |
| Network | Baseline, asymmetric delay, jitter, loss, duplication, reordering and burst outage | Wrong timeouts, divergence, correction size and recovery |
| Roles | Host and guest swapped, new and experienced, no microphone, downed and observer | Host advantage, unreachable actions, leaked information |
| Lifecycle | Join during load, suspend, host loss, reconnect after expiry, leave while settling | Wrong identity, duplicate items, stale channel, lost progress |
| Local | Controller disconnect, guest swap, shared pause, split-screen and focus changes | Cross-seat input, unreadable private UI and save leakage |

Use measured target profiles and document artificial settings separately. [Network emulation](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-network-emulation-in-unreal-engine) can reproduce lag and packet loss. Use real independent devices and the intended transport for the release path. Recheck the installed candidate, including invite or local join, core play, interruption, settlement and return. If the required hardware, accounts or connections are missing, keep the actual result unverified. For approved external testing see [Steam Playtest](https://partner.steamgames.com/doc/store/testing?language=english).
