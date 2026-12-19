# Connect game data to the dashboard

Use this with [content authoring](catalog.md) when the game loads content, routes, systems or locale tables. Trace a real shipped definition from its authoring file through the loader to an observable in-game result. Keep the game’s files authoritative. Point to an existing JSON array directly when possible. For other formats, use a reviewed, deterministic project export step. Never run a command from a manifest or load game code in the dashboard.

## Start small

Under the project root, create `docs/game/content.json`. The minimum configuration is `{"exports":["data/items.json"]}`. Each export is a UTF-8 JSON array of objects with a globally unique, stable string `id` and a string `kind`. Namespace IDs across tables. Use `kind` equal to `system` for gameplay systems. Extra fields stay in the game files. Keep secrets, player records, unreleased text and personal paths out of exports and local reports.

For a routed game, this example connects the title screen to a playable room, one system, an image and two locale tables.

```json
{
  "exports": ["data/game.json"],
  "expected": ["scene.title", "scene.room", "system.save"],
  "entries": ["scene.title"],
  "locales": {"en": "data/en.json", "ko": "data/ko.json"},
  "asset_roots": ["assets/ui"]
}
```

The corresponding `data/game.json` could contain the following records.

```json
[
  {"id":"scene.title", "kind":"scene", "name":"Title", "next":["scene.room"],
   "assets":["assets/ui/start.png"], "keys":["title.start"]},
  {"id":"scene.room", "kind":"scene", "next":[], "refs":["system.save"]},
  {"id":"system.save", "kind":"system", "name":"Save checkpoint"}
]
```

All paths start at the project root, including paths within rows. Use forward slashes. Hidden components, parent traversal, symlinks, URLs and absolute paths are rejected. Select only game-specific directories for recursive scanning.

| Input | Meaning and checks |
| --- | --- |
| `exports`, `expected` | Exported definitions must exist. Use optional `expected` for IDs required by the approved plan so deletion of an entire definition is visible even without incoming references. |
| `refs`, `next`, `entries` | References must resolve. Only `next` edges drive reachability from the declared entry IDs. Mark a terminal with `next: []`. Include alternative starts and genuine reentry points. Cycles are allowed. |
| `assets`, `asset_roots` | Each referenced file must be nonempty. Unreferenced files under optional roots are advisory. Inspect runtime naming, generated variants and indirect uses before cleanup. Never auto-delete files or add planned assets to the Asset Library from this report. |
| `keys`, `locales` | Supply a flat key-to-string JSON object per supported locale whenever rows have string keys. Each referenced translation must be present and nonblank. Review grammar, voice, fallback and in-game layout separately. |
| `sources` | For converted files, record a map from each original project path to its lowercase SHA-256 digest at export time. A changed file requires a fresh export. Never update hashes alone to clear a warning. |

## Connect the build

1. For web games, project the same modules or tables the loader consumes. For Godot, map scene and resource paths to project files. For Unity, resolve scene and ScriptableObject references in the editor. For Unreal, export the relevant Data Tables and asset references. Keep platform variants separate and represent the selected build. Derive IDs from stable game keys. Sort generated arrays and avoid timestamps that cause false changes.
2. For generated snapshots, regenerate after imports or authored data changes. Capture `sources` during the same export. Include the inputs that choose the roster and routes. Run a clean regeneration comparison before release to catch missing new files and exporter drift. The dashboard reads local files only. It cannot detect an omitted source that was never declared.
3. Run `python3 SKILL_DIR/scripts/game.py dashboard` from the game root with the skill’s actual path. Inspect **Game data** for blockers, group definitions by kind and follow both outgoing and incoming references. Resolve issues at their source and regenerate. A missing configuration means no export has been checked.
4. Play the affected paths and verify the packaged build can load the assets. Static edges cannot prove a branch is attainable with actual inventory or flags, or that a save migration works.
5. Follow [delivery verification](../workflow/delivery.md) to bind the review to the displayed content digest with `delivery.content | Verified | ... @input:<digest>`. Replace the placeholders with actual evidence and the full digest. It covers the configuration, exports, locale files, declared sources and referenced file bytes. Inspect changes before recording a new result. Unreferenced files remain advisory. Check dynamic loading and include real dependencies before relying on the result.
