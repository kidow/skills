# Game optimization

## Use at the appropriate stage

- Planning: research comparable games and target devices. Present [minimum specifications and core budgets](performance-budget.md) for owner approval. Do not claim measured support from estimates.
- Prototype: benchmark the riskiest interaction on a named target. Capture a baseline before scaling content.
- Feature or asset change: follow the normal [test cadence](../testing/index.md). Inspect likely costs and repeat the affected route. Avoid a full profiling campaign for unrelated edits.
- Milestones and release: profile representative peak scenarios, transitions and [sustained load](../testing/stress.md) on minimum and target hardware. Recheck release-like builds and document evidence gaps.
- After launch: investigate reported regressions by build and device with approved diagnostics. Reproduce locally and verify the patch against the last good version.

## Route by evidence

Start with [profiling](profiling.md) and open the relevant [tools](tools.md) and subsystem only. End with [regression comparison](regression.md).

- [CPU and scheduling](cpu.md)
- [GPU and submission](gpu.md)
- [Memory and garbage collection](memory.md)
- [Sprites, tiles and compositing](rendering-2d.md)
- [Geometry, visibility and shadows](rendering-3d.md)
- [Texture residency](textures.md)
- [Animation evaluation](animation.md)
- [Physics simulation](physics.md)
- [Agent updates and navigation](ai.md)
- [UI, layout and text](ui.md)
- [Audio mixing and streaming](audio.md)
- [Startup and streaming](loading.md)
- [Network and server time](networking.md)
- [Save cost and integrity](saves.md)
- [Distribution size](build-size.md)

## Select matching conditions

- Engines: [Unity](engines/unity.md), [Godot](engines/godot.md), [Unreal](engines/unreal.md), [Canvas and web engines](engines/web.md).
- Targets: [desktop and handheld](platforms/desktop.md), [mobile](platforms/mobile.md), [browser delivery](platforms/web.md).
- Scenarios: [idle and simulation](genres/simulation.md), [action and timing](genres/action.md), [worlds and multiplayer](genres/worlds.md), [UI-heavy and pixel games](genres/interface.md). For hybrids combine only relevant scenarios.
