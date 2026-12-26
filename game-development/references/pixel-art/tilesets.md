# Tile art and level data

Separate source tiles, adjacency rules, map instances and gameplay semantics. Map editors arrange tiles. They still require an authored or generated visual vocabulary.

## Author a minimal kit

- Choose tile dimensions, projection, grid origin and permitted transforms. Give every logical tile a stable ID independent of atlas position. Keep a mapping revision with the export.
- Use indexed pixel masks or [Pixelorama tile layers](https://github.com/Orama-Interactive/Pixelorama) for edges, interiors, convex and concave corners. Start with a small set of compatible surface motifs. Keep lighting and outlines consistent across rotations or draw the missing orientations.
- Define neighbor order explicitly. For a four-neighbor example assign north 1, east 2, south 4 and west 8. North plus east yields 3. Enumerate masks 0 through 15. If diagonals matter, define gated corner rules and enumerate legal combinations separately. Distinguish invalid combinations from missing art.
- Store terrain meaning independently from decoration. Derive visual variants from a stable world seed and coordinates so edits do not reshuffle unrelated areas. Preserve collision under purely cosmetic variants.

## Choose one map authority

For new 2D tile games compare [Tiled, engine editing and LDtk](../levels/tiled/index.md) on one representative layout. Connect actual tile art, collision and route evidence to Maps.

[Tiled](https://github.com/mapeditor/tiled) suits repeatable [map and tileset exports](https://doc.mapeditor.org/en/latest/manual/export/) and [Automapping rules](https://doc.mapeditor.org/en/latest/manual/automapping/). Confirm the pinned executable supports the requested formats. Inspect external tilesets, object references, transform flags, relative paths and chunk boundaries. The documented Linux CLI may need a display server.

[LDtk](https://github.com/deepnight/ldtk) suits semantic IntGrid layers, entities and [auto layers](https://ldtk.io/docs/general/auto-layers/). Pin the [JSON schema](https://ldtk.io/json/). Validate referenced level files, offsets, scale and generated tiles. Do not independently regenerate art from different rules at runtime.

## Fixture and regression

Build one small map with an isolated cell, a strip, T junction, inner corner, hole, doorway, occluding object, animated surface and adjacent chunk. Compare regenerated output with the reference. Check seams on all edges during scrolling, drawing order, navigation and spawn positions. Move one tile and verify the expected neighborhood changed. Repeat after repacking the atlas. Preserve [layout and seed approvals](../levels/index.md).
