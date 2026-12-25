# Godot

## Before importing

For a specific mechanic or engine feature, use the [official demo workflow](godot-demo-workflow.md) to find a native example first. Query the index by task. Avoid loading the entire catalog into working context.

1. Read project.godot, the exact installed engine version and flavor, renderer, language, platforms, export presets and existing add-ons. Never upgrade the project just to fit a package. For nested projects put `- Engine: Godot` in docs/game/progress.md.
2. Open the [Godot catalog](../assets/catalogs/godot.md) only for the current need. Search current versions from the publisher. Compare built-in features, the smallest direct implementation and a compatible reusable option under the same gameplay condition. For example, three fixed pickups can use a Resource and a signal. Stacks, equipment, drag-and-drop and multiplayer may justify a maintained inventory system. Record integration, content authoring, update, testing, migration and removal effort. Enter the decision in [godot.reuse](../../scripts/usage.md#godot-imports).
3. Ask one question at a time before a dependency changes ownership of state, scene architecture, persistent IDs, save schema or migration. Show the direct alternative, expected cost and escape route. Reuse explicit approvals. Follow [import and license rules](godot-imports.md) for code, materials, permissions and export checks.

## Representative slice

Compose a player scene, one room and a parent coordinating signals. Set input actions and the main scene explicitly. Keep global state limited to data that truly survives scene changes.

Use one representative scene to test the proposed reuse. Keep project-owned IDs and a narrow adapter between game logic and package APIs. Exercise one successful interaction, cancellation, scene reload and recovery after a missing dependency. For save changes load a copy of an old save, verify the converted result, then test rollback from a backup. Preserve original saves. Never expose plugin class names as permanent save IDs.

## Export proof

Match export templates to the engine, configure a target preset and test exported resource paths and writable user data. Reopen scenes to catch duplicate signal subscriptions.

Consult the [official Godot documentation](https://docs.godotengine.org/en/stable/tutorials/export/exporting_projects.html) for the installed version. Record the exact export route and verify the output on the requested device.
