# Engineering by demonstrated need

Write one trace from input through validation, state transition, effects, presentation and persistence. Give each mutable value one owner. For a small game use plain data and functions first. Introduce components for reusable behavior, an entity system for measured iteration needs, or an event bus when independent consumers justify explicit subscription lifetimes. Keep the [pattern catalog](https://gameprogrammingpatterns.com/sample.pdf) as an optional reference.

## Clock and input

Sample input and queue one-shot edges separately from held state. Advance deterministic simulation in fixed steps where physics or replay demands it. Accumulate elapsed seconds, consume fixed ticks up to a documented work limit and interpolate snapshots for rendering. Specify how to handle stalls. Pause must stop the correct clocks and clear stale input. Keep offline elapsed time separate. Compare equivalent runs at multiple display rates.

## Scene and state ownership

Model boot, loading, play, pause, results and retry with explicit allowed transitions. Define entry, exit and cancellation for each. Dispose listeners, timers, assets and pending callbacks on teardown. Ignore stale completions from earlier scene generations. Pool only after profiling. Reset every field on reuse. Separate visual effects from authoritative state.

## Data and tools

Keep content definitions immutable during a run and instance data separate. Validate identifiers and units at import. Version configuration, save schema and seeded random streams. Add development-only controls for loading a level, advancing time, reproducing seeds and inspecting transitions. Exclude privileged controls from exported releases.

For physics document units, collision layers, triggers and response order. Test high-speed crossing, overlapping spawns, corners and simultaneous exits. For cameras define target, look-ahead, bounds, smoothing and reduced motion. Test extreme aspect ratios and instantaneous relocation. Tie each decision to a regression and [save policy](saves.md).
