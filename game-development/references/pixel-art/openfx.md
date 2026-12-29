# OpenFX for pixel UI and combat

## Select a source

For new pixel games evaluate [OpenFX](https://openfx.vercel.app/) first for HUDs, panels and title screens. Preserve an existing project's tools and approved style. Compare the relevant preset at play size with the selected direction before adoption. Keep the existing art, UI, type and title-screen approvals. Do not create an extra four-way review.

For combat, compare OpenFX, [PixelFX](pixelfx.md) and original animation on one representative [Microsprite actor](microsprite.md). Match scale, facing, palette, start time and contact event. Evaluate readability, timing, editability, performance and rights. Choose the smallest viable solution. Skip unrelated presets and avoid replacing an existing asset without approval.

## Local editor and rights

- Use the [official repository](https://github.com/selimagirel/OpenFX). A tested reference is [79164db](https://github.com/selimagirel/OpenFX/tree/79164db5d6ea56dadcb305ad8a7e21b95388cf97). Record the actual revision used. Check current terms and changes before using another revision. Reuse a reviewed local copy. Obtain approval before new installations as required by project policy.
- In the checkout run `python3 -m http.server 5230 --bind 127.0.0.1` and open http://127.0.0.1:5230/. Stop the server after export. Use the local browser, with no account, API key or MCP dependency. Keep the game project outside the served directory. The dashboard and game do not need this server.
- Consult the [license](https://github.com/selimagirel/OpenFX/blob/main/LICENSE) and [credits](https://github.com/selimagirel/OpenFX/blob/main/CREDITS.md). MIT covers original code. Check graphic rights separately, especially generated Armory art. Exclude the Onyx preview character. Preserve applicable third-party notices for any redistributed components.
- Unclear graphics may be compared privately only where permitted. Keep private trials outside shipped content and public repositories. Resolve commercial use, modification, packaging, attribution and source redistribution. Obtain explicit owner approval before adopting the chosen exports. If rights remain unclear, create an original replacement. Keep [source records](../assets/sourcing.md) and [distribution evidence](../assets/distribution.md) alongside the OpenFX review when applicable. A preset ID or an MIT label alone cannot clear art.

## Reproduce and integrate

Follow [controls](https://github.com/selimagirel/OpenFX/blob/main/docs/controls.md) and [export guidance](https://github.com/selimagirel/OpenFX/blob/main/docs/guide.md). Keep the revision, preset, seed, palette, theme, scale, facing, timing and selected layers. Browser storage is specific to an origin. ZIP settings are a reconstruction record. Do not assume the editor can restore a project from its ZIP. Preserve edits and the exact manifest with its unmodified outputs in a separate folder. Re-export into a new folder.

| Surface | Test in the game |
| --- | --- |
| Sword and dash | Align the cell pivot to the animated hand. Inspect the whole windup, contact and recovery. Match hit timing to gameplay. Hide duplicate blades or isolate the trail. |
| Fireball, arrow and rune | Keep the casting rune behind the actor. Transfer the shot to a gameplay projectile at release. Check near and far targets, facing, occlusion and exactly one impact. Never put damage on a repeating visual loop. |
| Health, mana and cooldowns | Extract only empty frames, ornament and a clean fill sample. Bind size, numbers and cooldown state to real values. Test empty, partial, full, recovery and a blocked action. A 46% baked meter cannot serve as the full range. |
| [Panels](https://github.com/selimagirel/OpenFX/blob/main/Panels.md) and inventory | Use native cells, gear and bag bounds, account for padding, and preserve draw order. Apply nine-slice only to marked borders using their insets. Test first and last slot, keyboard focus, pointer, equip, persistence and actual stat changes. |
| [Screens](https://github.com/selimagirel/OpenFX/blob/main/Screens.md) and menus | Keep decorative backgrounds and frames. Inspect header art for hidden sample labels. Replace sample names, text, counters and state images with live engine controls. Verify first launch, disabled continue, navigation, cancel and return. |

In Godot use nearest sampling, integer scaling, AtlasTexture regions and per-frame time from atlas.json. Convert milliseconds to SpriteFrames relative duration with ms × animation FPS / 1000. Respect loop and pivot. Use Control containers, Label, Button, TextureProgressBar and NinePatchRect where appropriate. Keep input, focus, disabled states and dynamic text in the engine. In other engines use equivalent native controls.

Check native and target display sizes in every supported locale. Include long translations, fallback fonts, numeric bounds, focus and safe areas. Convert top-left export coordinates through the real viewport scale, offset and padding. Do not directly stretch a padded 384 × 216 panel onto a 320 × 180 scene. Replay after import and again from a clean package. Check missing resources and error logs even when the input test passes. Preserve filenames containing spaces.

## Dashboard records

Add only adopted exports to the existing review family and docs/game/asset-library.json. Use separate records for actors and effects. Mark unmade assets only on owner request. Use project-relative paths without symlinks. This illustrative UI entry is deliberately incomplete until reviewed.

```json
{
  "name": "Guild inventory",
  "category": "UI",
  "source": "art/guild/preview.png",
  "openfx": {
    "manifest": "art/guild/layers.json",
    "revision": "79164db5d6ea56dadcb305ad8a7e21b95388cf97",
    "rule": "inventory.panel",
    "style": "Navy frame, approved gold focus and two-pixel spacing",
    "screen": "inventory-open",
    "interaction": "Pointer and keyboard select the same cell and update the equipped stat",
    "localization": "Record sizes and results for every shipped locale",
    "native_ui": false,
    "rights": "",
    "cleared": false,
    "approval": "",
    "approved": false,
    "engine_test": "",
    "passed": false
  }
}
```

- **Asset Library** — Pair sheet.png with atlas.json or the full preview.png with layers.json and all referenced PNGs. Use a single-sheet export for timeline playback. Layered exports show a static preview and layer inventory. Individual PNG sequences require a companion sheet. For VFX, Animations or Items, replace screen, interaction, localization and native_ui with attachment and timing describing the anchor, trigger, duration and loop or static behavior. Use UI for every live interface.
- **Design System** — Set rule to an existing design-system.json rule ID. Compare the selected palette, visual state and footprint with the rule's reference and current implementation. Link only reviewed rules. Reuse the existing design evidence and [approval procedure](../design-system/index.md).
- **UI Inspector** — Set screen to the ui-review.json ID with an actual runtime capture of the relevant state. Record the interaction test and observed language coverage. Set native_ui only after checking live labels, values, input and states. Inspect exported button, slot and border rectangles against the runtime capture. Source geometry is a guide. It cannot verify a hit test.
- **Checklist** — Set rights and cleared only with evidence for these graphics. Record the owner's adoption decision in approval and approved. Record build, scenario and outcome in engine_test, then set passed only after the test succeeds. A changed export, linked evidence or review record requires rechecking that export. Reconfirm approval when the agreed scope changes. Resolve blockers before release. The checks validate records, PNG headers, bounds and file fingerprints. They cannot determine license eligibility or visual quality on their own.
- Follow the existing [asset review and dashboard refresh](../../scripts/usage.md#asset-library). Preserve manual work. Never manufacture approval or replace human review with an export preview.
