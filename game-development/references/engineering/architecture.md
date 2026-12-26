# Engineering by demonstrated need

Write one trace from input through validation, state transition, effects, presentation and persistence. Give each mutable value one owner. For a small game use plain data and functions first. Introduce components for reusable behavior, an entity system for measured iteration needs, or an event bus when independent consumers justify explicit subscription lifetimes.

For every game, maintain [Architecture](../../scripts/usage.md#architecture) as a small map of observed responsibilities and code paths. Start with one system if appropriate. Use the [Game Programming Patterns catalog](patterns/index.md) for a recurring problem and the [selection procedure](patterns/selection.md) before adding structural complexity. Test changes that preserve behavior. Ask one question at a time before changes to save compatibility, multiplayer authority, core rules or new costs. Apply existing dependency approvals separately. Follow [regression checks](patterns/validation.md) after implementation.

## Clock and input

Sample input and queue one-shot edges separately from held state. Advance deterministic simulation in fixed steps where physics or replay demands it. Accumulate elapsed seconds, consume fixed ticks up to a documented work limit and interpolate snapshots for rendering. Specify how to handle stalls. Pause must stop the correct clocks and clear stale input. Keep offline elapsed time separate. Compare equivalent runs at multiple display rates.

## Scene and state ownership

Model boot, loading, play, pause, results and retry with explicit allowed transitions. Define entry, exit and cancellation for each. Dispose listeners, timers, assets and pending callbacks on teardown. Ignore stale completions from earlier scene generations. Pool only after profiling. Reset every field on reuse. Separate visual effects from authoritative state.

## Library selection

1. Define the required behavior, target devices, engine version, export formats and performance budget. Inspect engine features, manifests, lockfiles and existing utilities first. Reuse a suitable capability already in the project.
2. For an unmet need, compare maintained open-source options using upstream repositories, release notes and package registries. Use find-github-repo when available and relevant. Verify the package identity, exact version, recent maintenance, issue resolution, test coverage, known advisories, license and redistribution obligations. Treat popularity as a discovery signal only.
3. Compare target compatibility, transitive dependencies, added build size, load time, memory, frame cost and migration effort against a small custom implementation. Reject options that fail a hard constraint. If no candidate fits, implement the smallest solution that satisfies the same acceptance tests. Document unresolved evidence rather than assuming compatibility.
4. For a selected library, use the project's package manager and version policy. Record the version, source, selection rationale, alternatives and required notices. Test the representative feature in the exported game on the target, including startup and teardown. Compare measurements with the baseline. If the target is unavailable, keep verification open. Recheck affected tests and license terms on upgrades.

## Data and tools

Keep content definitions immutable during a run and instance data separate. Validate identifiers and units at import. Version configuration, save schema and seeded random streams. Add development-only controls for loading a level, advancing time, reproducing seeds and inspecting transitions. Exclude privileged controls from exported releases.

For physics document units, collision layers, triggers and response order. Test high-speed crossing, overlapping spawns, corners and simultaneous exits. For cameras define target, look-ahead, bounds, smoothing and reduced motion. Test extreme aspect ratios and instantaneous relocation. Tie each decision to a regression and [save policy](saves.md).
