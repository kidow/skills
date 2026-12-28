# Pixel characters and motion with Microsprite

Use local Python and Pillow for new pixel characters. Deliver a layered .microsprite master, transparent PNG sheet and timing data. Keep the original tool and source of existing characters. Do not bulk-convert past work or reopen approved families merely to adopt this workflow. See [character construction](characters.md), [animation](animation.md) and [engine integration](engine-integration.md).

## Plan the actor

1. Read the approved palette, target camera and gameplay events. At play size, test silhouette against the brightest and darkest tiles. Choose a grid from the required detail and reach. Try 16 px for a small blob, 32 for a readable weapon or 64 for articulated wings. Keep a common world pixel scale.
2. List actions by state and facing. Record each trigger, anticipation, contact, recovery, cancellation, loop and next state. Include only supported actions. Agree on a grounded pivot and sockets in cell coordinates. Reserve transparent space for extremes. Spawn long projectiles and beams separately.
3. Prototype a neutral pose and one defining action. Show the motion over real tiles with representative effects in the existing art review. Reuse the approved family. Escalate style changes, ambiguous departures and replacements of existing art.
4. Draw keys first, then breakdowns. Separate rear equipment, body, front equipment and effects as needed. Use transparent cels for absent parts. Keep asymmetric details on the correct side. Split a layer when its draw order changes.

| Actor | First test | Failure to catch |
| --- | --- | --- |
| Knight | Plant the shield foot, wind up, cut and settle | Trail starts before contact or blade crosses the shield |
| Mage | Hold the gather pose and release a separate orb | Glow hides the tell or drifts away from the staff |
| Archer | Pull the string, release and recoil | Arrow duplicates at the handoff to the projectile |
| Goblin | Contrast a short lunge with a longer recovery | Fast attack has no readable warning |
| Slime | Compress, stretch, float, land and recover | Ground slides or hit flash hides the next tell |
| Dragon | Offset wing, torso and tail beats, open jaw before fire | Clipped wing tip or displaced breath origin |

## Local production without MCP

Use [microsprite.py](../../scripts/microsprite.py) from the skill scripts directory with Pillow available. No account, browser, network or MCP server is needed. Use a fresh destination for exports. Keep the generator, inputs and seed when applicable. Choose one editable master per revision. If someone edits the project, preserve those changes and export from that revision.

In the local drawing script, pass ordered bottom-to-top layers of equally sized Pillow RGBA images. This example assumes two original poses and two matching weapon cels already exist.

```python
from pathlib import Path
import json
import microsprite

project = microsprite.build(
    {"Body": [ready, strike], "Weapon": [raised, extended]},
    [{"name": "slash_e", "from": 0, "to": 1}], [150, 50], fps=10)
with Path("knight.microsprite").open("x", encoding="utf8") as f:
    json.dump(project, f)
```

Run `python3 microsprite.py knight.microsprite staging`. Keep the PNG and TRES together. The JSON array provides clip ranges and millisecond holds for other importers. Use the PNG at 1×, nearest sampling, no trimming or smoothing. In Godot assign the SpriteFrames resource to AnimatedSprite2D. Select named clips explicitly. The default track spans all frames. The generated tracks loop for inspection. Disable loops on one-shots in the runtime copy and verify the final state. Test that a 150/50 ms pair at 10 fps has relative durations 1.5/0.5.

This helper supports a subset of v1 projects with visible layered RLE cels, binary alpha, explicit durations (20–5000 ms), inclusive zero-based tags and a single horizontal strip. Use the editor's supported canvas sizes. Split long sets by facing or action before exceeding 512 frames or 16384 px width. Keep unsupported originals intact. Check [Microsprite tools](https://microsprite.com/docs/agents/tools) and [export guidance](https://microsprite.com/docs/import-export) when formats change. If appropriate, load the [editor](https://microsprite.com/editor), disconnect before opening local art, import the project and compare the 1× export. Do not upload private files or claim an editor round trip without testing it.

## Asset Library and checklist

Add each produced sheet to its existing review family and docs/game/asset-library.json. Only list unmade assets when designated by the user. Example after actual testing, with illustrative values to replace:

```json
{
  "name": "Knight",
  "category": "Characters",
  "source": "art/knight.png",
  "microsprite": {
    "project": "sources/knight.microsprite",
    "resource": "art/knight.tres",
    "anchor": "Feet (16,30), hand socket per pose",
    "actions": "slash_e once, contact on frame 1, return to idle",
    "engine_test": "Build 42, arena, keyboard attack and cancel, contact aligned, test log qa/knight.txt"
  }
}
```

Use project-relative paths. Include the actual resource if present. Leave engine_test empty until played. Refresh the review snapshot and dashboard. The player derives clips from project tags, including per-frame holds. Compare full speed, slow motion, single steps and seam. The checklist checks layered composition, sheet pixels, metadata and review freshness. A changed master, sheet, linked resource or review record reopens that actor. A browser preview cannot certify runtime behavior.

Before marking Verified, inspect palette and silhouette, foot slip, attachment drift, event timing, facing transitions, hit interruptions and recovery at gameplay scale. Record the build, input and observed result in engine_test. For inaccessible targets retain the missing evidence and continue independent checks. Keep the standard approval and release checks.
