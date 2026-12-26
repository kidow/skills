# LDtk source and engine evidence

Use the [Maps manifest](../../../scripts/usage.md#maps) and the shared dashboard command. The [reader](../../../scripts/ldtk_audit.py) runs locally in the dashboard process with Python's standard library. It reads LDtk 1.5.x projects, root levels or worlds, and embedded or external levels up to 64 MB per file. Validate against the [pinned schema](https://ldtk.io/json/) separately. Keep large art out of JSON. For a new schema or unsupported projection, adapt and test the importer before claiming verification.

## Authoring side

Use one map row per level. Set source to the project-relative .ldtk path and level_iid to the selected level's iid. Include all used external tileset images in assets. Paths in the map manifest are relative to the game root. LDtk paths are relative to the .ldtk file and must resolve within that root. Keep the project and external levels out of dependencies because they are tracked directly. Include shared import scripts and any extra inputs there.

For example, a manifest entry within maps might be:

```json
{
  "id":"tower", "editor":"LDtk 1.5.3", "kind":"authored",
  "source":"maps/castle.ldtk", "level_iid":"room-id",
  "revision":"r3", "approval":"Owner review 3",
  "export":"proof/tower.json", "dependencies":["tools/import.gd"],
  "assets":["art/stone.png"], "algorithms":["guard-route"]
}
```

## Runtime side

Instrument the actual imported scene before movement. Normalize positions back to native level pixels. Keep the [common report](../../../scripts/usage.md#maps) including build, play, routes, collision, zones, performance and passed. Add the following fields to that report. This illustrative fragment describes a 32 by 16 level. Replace every value with measured data.

```json
{
  "width":32, "height":16,
  "layers":{"Base":"proof/base.png","Masonry":"proof/stone.png"},
  "auto_preview":"Masonry", "tiles":1, "tiles_valid":true,
  "objects":[{"id":"start-id","kind":"spawn","entity":"Start","fields":{},"x":8,"y":8}],
  "imported_ids":["start-id"],
  "ldtk":{
    "level_iid":"room-id",
    "layers":{
      "Terrain":{"grid":[2,1,16,0,0],"cells":[0,1],"auto":[[16,0,0,0]]},
      "Actors":{"grid":[2,1,16,0,0]}
    }
  }
}
```

- Key the imported layer table by LDtk identifier. Include every layer, even empty entity layers. grid holds cell width count, height count, cell size in pixels, total X offset and total Y offset. Emit cells only for IntGrid as a flat row-major integer array, up to 262144 cells per layer.
- Emit tiles for nonempty gridTiles and auto for nonempty autoLayerTiles. Each ordered entry is [level pixel X, level pixel Y, original tile index, flip flags]. Include stacked placements. Sum both counts in the top-level tiles number. Report the actual observed tile index after resolving the sheet, including overrides. For auto paint supply a separate aligned transparent pass named by auto_preview above the base image in layers.
- For every authored entity export the observed IID as id, gameplay kind, original type as entity, anchor x and y, and fields keyed by identifier with values normalized to LDtk JSON. Preserve references as levelIid, layerIid, entityIid and worldIid objects. Include target and arrival on portals. Retain source IDs through import. Keep runtime-only effects outside the authored-object table.
- Read back actual engine data and imported_ids. Never construct the engine side by copying source values. If the engine bakes away layers, instrument the import boundary before baking, check final runtime results separately and leave unavailable comparisons pending.
- Use [Super Simple Export](https://ldtk.io/docs/game-dev/super-simple-export/) for extra inspection images or CSVs. [TMX conversion](https://ldtk.io/docs/game-dev/exporting-tiled-tmx/) can change arrays, anchors and grids. Neither export establishes engine parity.
