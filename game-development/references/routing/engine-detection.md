# Project evidence

Run detection in the actual game root. Inspect the manifest, active entry point, lockfile and installed engine version. Detection is a hint. Never run project code to identify the engine.

| ID | Root signal |
|---|---|
| godot, unity, unreal | project.godot, ProjectSettings/ProjectVersion.txt, or a .uproject |
| phaser, pixi, three | Direct package.json dependency on phaser, pixi.js or three |
| bevy, ebitengine | Bevy dependency in Cargo.toml or Ebiten module in go.mod |
| pygame, love2d | Python import or requirement, or love callbacks in main.lua |
| defold, roblox | game.project or a Rojo project tree with class metadata |

Multiple hits can mean tooling alongside a game, or two active renderers. Inspect the requested feature and actual imports. Ask one question only if the target remains ambiguous. Use --engine with the confirmed ID. No signal, invalid metadata, inline CDN imports or a nested project require manual inspection. For empty folders use [engine selection](../engines/index.md). For plain Canvas or unsupported engines keep local references. Never switch frameworks to fit an external skill.
