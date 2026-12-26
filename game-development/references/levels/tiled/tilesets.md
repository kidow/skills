# Tilesets and identity

Follow the [tile art kit](../../pixel-art/tilesets.md). Set grid origin, projection, tile dimensions, margin, spacing, draw offsets, anchor and transformation policy. Use shared external tilesets for authoring. Preserve stable gameplay IDs separately from atlas order.

Read [global tile IDs](https://doc.mapeditor.org/en/stable/reference/global-tile-ids/). Zero is empty. Preserve transform flags when rendering and clear the four upper bits before resolving the greatest firstgid at or below a tile. Validate local indices and gaps in image collections. Compare collision transforms for flips and diagonal changes.

Register approved art once in Asset Library. Link its source paths from maps.json. Include external metadata, collision definitions and animation frames in dependencies. Test camera seams and texture sampling in the packaged build.
