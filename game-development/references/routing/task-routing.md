# Map intent to implementation

Use the [specialist task table](specialists.md) for sprites, readability, balance, browser QA, web 3D, alternating turns, Unity atlases, Godot synthesis and Phaser Matter or migration work. Generic art, audio and physics requests keep their existing routes.

Translate the request in any language into explicit task IDs. The CLI accepts normalized IDs, not arbitrary prose. Use --help for accepted aliases or the exact upstream name. Include only relevant topics in priority order. The resolver considers engine, shared discipline, genre and workflow in that order, removes duplicates and caps external results at three. Split unrelated work and reroute when the task changes.

| Request | Local authority | Example topics after --task |
|---|---|---|
| Godot double jump | [Platformer](../genres/platformer.md) | movement platformer |
| Godot procedural rooms | [Generation](../levels/generation.md) | tiles procedural roguelike |
| Unity inventory persistence | [Inventory](../ui/inventory.md), [saves](../engineering/saves.md) | inventory saves rpg |
| Unity package growth | [Size](../optimization/build-size.md) | size performance |
| Unreal AI | [Behavior](../ai/behavior.md) | ai utility |
| Web asset loading | [Loading](../optimization/loading.md) | gltf lighting |
| Tower defense waves | [Tower defense](../genres/tower-defense.md) | navigation tower-defense |
| Branching dialogue | [Visual novel](../genres/visual-novel.md) | dialogue visual-novel |
| UI or asset production | [UI](../ui/index.md), [art](../production/art-production.md) | ui art |
| Timing and feedback | [Motion](../production/motion.md) | camera feel audio |
| Engine testing and packaging | [Testing](../testing/index.md) | test build |
| Store preparation | [Desktop](../publishing/desktop.md) | steam or itch individually |

For movement, derive tuning from the measured controller before layout. For camera smoothing compare equal wall time across frame rates and reset interpolation on teleport. For shaders verify texture formats, color space, alpha and fallback on actual targets. For saves test interruption and backward migration. For engine-specific APIs verify the installed version even when a matching document exists.
