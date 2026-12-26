# Choose the map editor by the hardest edit

Use this decision for a new spatial game or a proposed change of editor. Keep existing projects and reviews intact. Require a concrete benefit and owner approval before migration. Keep one editable source per layout. Never maintain independent edits in an export, the dashboard or an imported scene.

## Choose the first trial

Start with the constraint most likely to break production. For hybrids, use the row with the most expensive failure. A genre name alone cannot settle a choice.

| Game and dominant constraint | First trial | Edit that will expose a bad fit |
| --- | --- | --- |
| Metroidvania or connected dungeon | [LDtk](ldtk/worlds.md) | Move a room, test both portal directions, unlock a shortcut, reload a save |
| Pixel platformer or movement puzzle | [LDtk](ldtk/intgrid.md) | Narrow a gap, move a one-way platform and check jump clearance after repaint |
| Action RPG, stealth, horror or switch puzzle | [LDtk](ldtk/entities.md) | Move a patrol, trigger or key and verify references and sight lines |
| Roguelite with handmade rooms | [LDtk](ldtk/index.md) and runtime assembly | Rotate or substitute a room, replay seeds and verify sockets |
| Farming, town building or layered tile terrain | [Tiled](tiled/index.md) | Repaint a coast, path and fence intersection and re-export the objects |
| Isometric RPG, hex tactics, large scrolling chunk map | [Tiled](tiled/index.md) | Test picking, occlusion, negative coordinates and chunk seams as applicable |
| Scripted tile export and complex rule outputs | [Tiled](tiled/automation.md) | Run the pinned exporter twice and compare paths, objects and terrain |
| Physics, 3D, engine lighting, native navigation or scripted scenes | Engine editor | Move a collider and rebuild navigation, light and camera dependencies |
| Runtime sandbox or fully generated worlds | Engine generator and seed fixtures | Revisit a chunk after save/load and test deterministic changes |

Check [Tiled capabilities](https://www.mapeditor.org/), [Automapping](https://doc.mapeditor.org/en/stable/manual/automapping/) and [LDtk world layouts](https://ldtk.io/docs/general/world/) against the target engine. Either tool can automate terrain. Prioritize semantic cells for gameplay or richer map projections and rule outputs as needed.

## Run one representative trial

1. Pick one real short route with a spawn, boundary, hazard or event, and a destination. Include the riskiest feature such as a portal, slope, animated tile or network spawn. Keep assets, scale and target build fixed.
2. Author, import, play, change a meaningful detail, reimport and replay. Observe lost fields, collision, visuals, controller movement, repeat edit time, manual repairs and reproducibility on a clean checkout.
3. If the workflow is sound, stop. Only when integration or repeat cost is unclear, reproduce that same test in the strongest alternative. Record the uncertainty, measurements for both and the deciding trade-off. Do not mandate three trials. Remove trial outputs from shipping inputs.
4. Record one project decision and its representative map in [Maps](../../scripts/usage.md#maps). Require the representative map's current engine verification. Reuse the decision across maps, preserve [individual layout and generation reviews](index.md), and reopen the choice on an editor change. If no space matters, record the scope reason instead.
