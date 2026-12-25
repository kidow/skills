# Godot sources by task

Start with the [official demo finder](../../engines/godot-demos.md) and [task lookup](../../engines/godot-demo-workflow.md). Use this shortlist to continue a fresh search. Inspect the exact tag, maintenance, open compatibility issues, dependencies and the license of every included file. The checks below are suggested experiments. Listing a project here never means it passed them.

## Find a compatible release

- Start at the [Godot Asset Store](https://store.godotengine.org/). Godot [introduced editor integration for 4.7](https://godotengine.org/article/introducing-the-godot-asset-store/). Check the [legacy Asset Library](https://godotengine.org/asset-library/asset) for older versions and missing listings. [Migration was not automatic](https://docs.godotengine.org/en/stable/community/asset_store/what_is_asset_store.html). Match the publisher and repository before trusting a mirror.
- Search by function, engine minor and target, for example “tile transitions Godot 4.5 web”. Check [Awesome Godot](https://github.com/Calinou/awesome-godot) for leads and [official demos](https://github.com/godotengine/godot-demo-projects) for the smallest native alternative. Pick the matching release branch. Review demo media separately from code.
- Inspect the publisher's release archive and changelog. A repository default branch may target a future engine. Compare the newest compatible stable release with the project's installed version. Record date, alternatives, support evidence and why a rejected dependency would cost more. Never fetch protected music as part of a pack.

## Scenes, art and tools

| Need | Candidate and license lead | Smallest useful comparison |
|---|---|---|
| Modular 3D level and player | [Kenney 3D Platformer](https://github.com/KenneyNL/Starter-Kit-3D-Platformer) lists MIT code and CC0 models, sprites and effects | Import one platform, verify character scale and collision. Keep model provenance separate from controller code. |
| Reusable 2D scene | [Godot 2D demos](https://github.com/godotengine/godot-demo-projects/tree/master/2d) | Compare a native scene with a single adapted demo. Inspect input actions and missing external resources before copying. |
| Sprite focus and hit feedback | [Godot Shaders outline](https://godotshaders.com/shader/2d-outline-inline/) identifies CC0 code. Preview art needs separate clearance. | Compare shader and authored outline on a packed sprite at camera zoom. Inspect bleeding and thin edges. |
| Pixel scenery | [PixelPlanets](https://github.com/Deep-Fold/PixelPlanets), MIT repository | Check shader language and renderer compatibility first. Compare a static background on a low-power target. |
| Tile painting | [Better Terrain](https://github.com/Portponky/better-terrain), Unlicense | Compare native TileSet terrain connections on an inside corner, diagonal and runtime edit. Verify maps remain editable on removal. |
| 3D landscape | [Terrain3D](https://github.com/TokisanGames/Terrain3D), MIT native extension | Compare meshes or GridMap against one streamed region. Measure collision, load time and target memory. |
| Menu scenes | [Maaack Menus Template](https://github.com/Maaack/Godot-Menus-Template), MIT code | Compare one settings screen with native Control and Theme. Verify gamepad focus and persistence without replacing the project's main scene. |
| Camera | [Phantom Camera](https://github.com/ramokz/phantom-camera), MIT | Compare Camera2D or Camera3D smoothing with a target change, interruption and return. |
| Transition | [Universal Fade](https://github.com/KoBeWi/Godot-Universal-Fade), MIT | Compare a CanvasLayer and Tween with scene transition support. Check input and pause during a cancelled transition. |
| Input | [Input Helper](https://github.com/nathanhoad/godot_input_helper), MIT | Compare InputMap alone with hot-swapping controllers, rebinding and restoring defaults. |
| Testing | [GUT](https://github.com/bitwes/Gut), check the release license | Match the framework to the engine. Exercise one headless test from a clean checkout and exclude test content from export. |

## Systems the game may depend on

The following repositories identify MIT code. Recheck individual releases, bundled art, fonts, examples and native dependencies. Most adoption decisions here involve state ownership. Read the [integration workflow](../../engines/godot-imports.md) before opening a project.

| System | Direct baseline and alternatives | Acceptance experiment |
|---|---|---|
| Dialogue | A line table and signals for simple conversations. [Dialogue Manager](https://github.com/nathanhoad/godot_dialogue_manager) for branches driven by game-owned state. [Dialogic](https://github.com/dialogic-godot/dialogic) for timelines, portraits and events. | Localize a choice, interrupt a line, reload the branch and verify a reward fires once. Check subtitle and voice IDs independently. |
| Quests | An enum and objective counters for linear tasks. [Questify](https://github.com/TheWalruzz/godot-questify) for graph editing. | Complete objectives out of order, save midway, reconnect a signal and prevent duplicate rewards. |
| Inventory | Typed item resources and a stack map for small sets. [Inventory System](https://github.com/expressobits/inventory-system) for modular inventory logic and UI. | Split and merge stacks, cancel a transfer into a full bag, reload, and reconcile simultaneous transfers if networked. |
| Content data | Resource files for a few definitions. [Pandora](https://github.com/bitbrain/pandora) for a shared content database. | Rename an item without changing its ID, detect dangling references and reopen an old save. Keep mutable instance state separate. |
| Enemy AI | Start with one explicit state machine. Compare [Beehave](https://github.com/bitbrain/beehave) behavior trees with [LimboAI](https://github.com/limbonaut/limboai) trees and hierarchical state machines. | Interrupt pursuit, lose the target and return to patrol. Measure simultaneous agents. Verify native binaries or custom export templates for the selected LimboAI build. |

When several systems overlap, assign one owner for each fact. For example, dialogue emits an intent, the quest system checks eligibility and inventory applies a transaction keyed by reward ID. Test a reload between intent and completion. Keep a removable adapter and document which game-owned values must survive an upgrade.
