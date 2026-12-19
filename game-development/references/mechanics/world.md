# Objectives, encounters and world state

Use for authored quests, procedural routes, timed events or dynamic encounters. Reuse existing map and content IDs. Sketch a route the player can actually take before building tools.

## Quest and dependency graph

1. Give each objective a stable ID, entry predicate, completion event, failure or abandonment route, reward and next visible clue. Choose whether progress before acceptance counts, which counters survive resets and who gets credit in co-op.
2. Draw dependencies on items, places, skills and exclusive flags. Starting at spawn, add the states reachable by legal actions. Branch when actions spend resources or set mutually exclusive flags. Combining both branches into a single inventory can hide a dead end.
3. Identify unavoidable objectives and run a shortest legal route, a plausible detour and a failure path. Test the last consumable spent early, a defeated quest giver, a full inventory, a closed shortcut and a checkpoint just before a branch.
4. Grant completion and rewards once. Resume during dialogue, during hand-in and after the reward. Re-entering the scene should restore the chosen outcome. Keep the journal, map and dialogue consistent.

Example failure fixture. Either door A or door B consumes the only key. B leads to an optional room. If the required exit lies behind A, test choosing B first. Supply a return route, a replacement key or a clearly communicated irreversible choice consistent with the game.

## Encounter pacing

| Input | Design rule to choose | Check |
| --- | --- | --- |
| Threat budget | Cost by enemy role, concurrency cap, elite limit | Two cheap ranged attackers covering a choke can outweigh an expensive melee unit. |
| Spawn eligibility | Distance, line of sight, reachable paths, camera and safe zones | Block every candidate. Defer or use an authored fallback without looping. |
| Wave completion | Dead, escaped, disabled and delayed enemies | Remove the last enemy off-map. Verify a recoverable end condition. |
| Breathing room | Recovery window, resupply cost and next telegraph | Enter on low health and with the strongest build. Compare downtime and response time. |

Separate director decisions from [individual AI](ai.md). Save wave index, outstanding obligations and random stream state when resuming mid-encounter. Keep a trace of eligible locations and rejection reasons for a failed seed.

## Clocks and changing terrain

Distinguish simulation ticks, real time, UI time and offline catch-up. Define which clock advances in each pause, cutscene, background, travel and reconnect state. For a crossing from 23:59 to 00:01, resolve the scheduled midnight event once. Jump over multiple days and load an older save to check duplicate grants, missed objectives and bounded work.

For weather, tides, destructible paths or locked areas, resolve changes in a stable order. Rebuild affected navigation, update world cues and check characters standing on removed ground. Retain an accessible route to mandatory progress or provide a deliberate recovery state.

Record the seed, route, key decisions, first divergent event and outcome. Automate reachability for generated layouts where feasible. Replay representative and failing cases with the real camera, controls and progress indicators.
