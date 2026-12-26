# Automatic tile painting

Choose an IntGrid with a linked tileset for simple terrain. Use a pure AutoLayer sourced from the same IntGrid for independent foreground and background passes. Read the [official rule examples](https://ldtk.io/docs/general/auto-layers/).

1. Cover isolated cells, edges, inside and outside corners, thin bridges, joins and the level border. Put specific rules ahead of broad fills and verify overlap behavior. Keep readability-critical ledges deterministic.
2. Move one wall. Confirm both old and new edges update, hidden collision stays intentional, and decoration never conceals a hazard. Repeat with the same seed before drawing conclusions about randomized variants.
3. Import emitted gridTiles and autoLayerTiles in their own draw orders. Multiple tiles can occupy a cell. Preserve flips, offsets and actual tileset overrides. Avoid a second independent painter at runtime.
4. Export the base and a transparent auto-paint pass at the same size. Toggle Auto paint and IntGrid in Maps. Check seams, occlusion and scaling at actual camera zoom in the game. Register each external sheet in Asset Library with its provenance. Keep unused candidates outside the production list.
