# Choose an engine with a delivery test

Use [engine export recipes](../delivery/builds.md) to turn the first working slice into a reproducible local build and CI check.

Respect existing projects. For a new game ask about team experience, target devices, distribution, 2D or 3D, language, licensing budget and hard integrations. Check current official terms and target export support before committing. Reject options that fail hard constraints. Compare the strongest remaining options by iteration time, editor needs, runtime footprint, maintainability and availability of relevant extensions.

Use a representative spike with actual input, one asset, one save and a target export. Record version, command or editor profile, startup, build size, frame time, unresolved blockers and decision. Pin the selected version. Avoid benchmarking an empty editor scene against a release build.

- [Godot](godot.md) for scene-based 2D or 3D authoring.
- [Unity](unity.md) for component workflows and C# teams.
- [Unreal Engine](unreal.md) for advanced 3D and content-heavy workflows.
- [Phaser](phaser.md) for browser 2D scenes and game systems.
- [PixiJS](pixi.md) for custom 2D behavior around a renderer.
- [Three.js](three.md) for custom 3D browser scenes.
- [PlayCanvas](playcanvas.md) for collaborative 3D browser workflows.
- [Canvas](canvas.md) for a small dependency-light 2D experience.

These are starting points. Check toolchain versions locally before choosing commands. Continue with [architecture](../engineering/architecture.md) and the relevant [channel](../publishing/index.md).

## Reproducible start

Inspect engine markers, lockfiles, scripts, editor settings, export presets and CI before selecting tools. For each needed capability record the detected path or project command, actual version, supported target and one passing probe. Distinguish missing, installed, runnable and verified on target. Do not print credentials or machine-specific information in shared guides.

For a blank project, confirm the chosen engine and target. Use that version's official starter in an empty directory. Pin dependencies, record the startup scene and configure the first input. Verify an input changes visible state, export to a clean directory and reopen the artifact outside the editor. Record commands, logs and deployment prerequisites. If the editor is unavailable, prepare portable data or rules and keep device verification explicitly open. Do not replace an agreed engine without asking.
