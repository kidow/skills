# Debugging from the first playable build

Implement these capabilities in the game project. A guide or a dashboard link alone does not establish that a feature works. Use existing engine facilities where they cover a need. Keep small games lightweight.

## Separate the environments

1. Provide ordinary play with player controls and a separate development entry point or build profile. Display a persistent development label and build ID in debug mode. Use distinct storage namespaces, fixture accounts and test services. Never import real credentials or modify real saves, purchases, leaderboards or analytics.
2. Use a developer-only module for inspection and state changes. Exclude it at build time. A hidden button, URL flag or runtime toggle alone is insufficient. Keep preview services on loopback. When staging is needed, use an isolated test environment and the same export process as release.
3. Record both verified launch paths in [dashboard inputs](../../scripts/usage.md). For native targets give the exact editor scene, build profile or local command. If startup fails, show the failure and last tested revision. Never present an untested path as runnable.

## Minimum development controls

From the first playable build, let the debug entry point and automated checks share a [temporary state builder](../testing/targeted.md). Expose only parameters needed by current mechanics. Verify setup, reset and isolation before adding more controls.

- Add an input that toggles a debug panel without consuming game actions. Support an accessible alternative on touch or controller targets. Restore focus and pause state when closing.
- Display scene, gameplay state, frame time and recent errors. Show position, entity count, draw calls, memory or seed only when applicable and measurable. For turn-based games show action number and turn owner. Mark unavailable data explicitly.
- Provide a repeatable restart, inspectable state and direct access to the current feature. Where applicable, allow pausing, stepping one simulation tick and changing simulation speed without changing the device clock. Route test changes through normal validation. Make reset affect only test storage.
- Record bounded recent inputs, transitions and errors. Include build, content version, initial state, seed and simulation ticks when applicable. Keep logs local and redact personal data. Capture a screenshot or sanitized save when useful. Never assume a seed alone reproduces a run.

## Extend by mechanic

Select all matching rows when the mechanics appear. Revisit the selection after each new feature.

| Mechanic | Add to the development build | Reproduce |
|---|---|---|
| Action, movement, racing or sports | Collision shapes, grid, velocities, camera bounds and checkpoint jump | Cross an edge at high speed and restart |
| RPG, collection or crafting | Test inventory, level, unlocks, transaction ledger and quest flags | Full bag, last resource, repeated claim |
| Idle or incremental | Simulated elapsed time, production breakdown, cap and reset preview | Return twice after an offline cap |
| Generated maps or roguelikes | Seed, generator version, room jump and route overlay | Replay a failing seed with identical decisions |
| Puzzle, board or card | Stage selector, legal moves, state history and deterministic draw order | Last legal move, undo and restored state |
| Story, social or exploration | Chapter entry, character knowledge, branch history and access conditions | Skip an encounter and rejoin the main path |
| Strategy, management or AI | Path costs, current goal, decision scores, queue and resource changes | Block a route or exhaust a resource |
| Rhythm and music | Section seek, audio clock, input offsets and cue markers | Resume at a tempo change |
| Multiplayer | Isolated test clients, connection state and local delay simulation | Reconnect during a shared result |

## Verify and reproduce

Create small versioned fixtures from a clean start and the boundary states needed for the current feature. With [save support](saves.md), test loading twice and confirm the ordinary profile remains unchanged. For stateless games use a deterministic setup function. Record the expected next action and resulting state. Replay against the same build and compare the earliest diverging tick. For network or timing-dependent defects report nondeterminism and manual steps.

Exercise both launch paths. Toggle the panel repeatedly, inspect a real value, change a fixture, restart and return to ordinary play. Check that input listeners, time scale and test data do not leak. Attach reproduction evidence to the [bug record](../quality/release.md).

## Shipping boundary

Build a clean release. Inspect the final package and build dependency list for debug modules, test menus, fixture files, local service endpoints and dashboard files. Launch the exported game outside the editor. Try the development shortcut and development entry route. Verify that debug actions cannot be invoked and that player storage works normally. Record artifact digest, commands, target and observed results. Treat exposed development controls or test data as blockers. Keep unavailable target checks unverified.
