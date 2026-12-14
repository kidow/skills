# Pursuit, search and escape

Use the [shared AI guide](../ai/behavior.md) for planner choice and navigation. Separate an encounter scheduler's pacing decisions from an actor's knowledge. Define the observation, memory, tell and termination of every state.

| State | Trigger and memory | Visible or audible feedback | Exit |
|---|---|---|---|
| Routine | Follow an authored route | Predictable rhythm | Notice a valid cue |
| Investigate | Retain last stimulus position and time | Pause and orient | Confirm, lose interest or reach the location |
| Pursue | Update position only with current evidence | Distinct movement and warning | Lose evidence or reach the encounter outcome |
| Search | Visit plausible points near the last observation | Slower, interrupted movement | Reacquire or exhaust a bounded search |
| Withdraw | Release active pressure | A reliable departure cue | Return to routine after recovery |

Specify sight occlusion, light, sound propagation, stimulus priority and memory expiry. Define hiding before discovery separately from entering cover while observed. Keep a path to recovery. Avoid unavoidable re-entry loops at checkpoints and instant relocation into a visible area. If a supernatural rule breaks expectations, introduce it in a recoverable encounter.

Record seed, simulation tick, perceived events, last known location, state transitions and reasons in development builds. Replay loss of sight, unreachable paths, doors closing mid-route, repeated hiding, pause/load, low frame rate and simultaneous players. Verify that a previously observed player can escape and that a new clue can legitimately restart the search.

[Building Fear in Alien: Isolation](https://www.gdcvault.com/play/1021852/Building-Fear-in-Alien) identifies the creature's senses as a design concern. The state table here is a proposed prototype, not a reconstruction of that game's implementation.
