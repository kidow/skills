# Pixel art import and runtime checks

## One round trip before bulk production

Use a tiny test scene with a known pixel ruler, a contrasting seam, a moving sprite, a tile edge and an effect if relevant. Save native source, export and imported screenshots separately. Match camera, time and seed. Record engine, renderer, target, importer version and settings.

- Set a shared pixel-to-world conversion. Use nearest sampling for crisp sprites. Check mipmaps, compression, atlas padding, extruded edges, alpha convention and color space against the approved reference. Review minified art separately if zooming out.
- Preserve original rectangle, trim offset, logical pivot and coordinate origin. If an untrimmed pivot is (8, 15) and the trimmed rectangle starts at (2, 3), the local pivot is (6, 12) in the same top-left coordinate convention. Convert origin and units only once.
- For a fixed logical viewport choose a supported scale policy. At 320 × 180 into 1366 × 768, integer scale 4 leaves 43 pixels on each side and 24 above and below. If the display is smaller than the logical frame, choose an explicit alternative layout rather than a zero scale. Test pointer mapping through the same transform.
- Keep physics continuous when required. Snap final camera-relative render positions consistently. Check slow pursuit, diagonals, moving platforms and seams near the origin and across negative coordinates.

## Target-specific inspection

| Target | Inspect in the actual build |
|---|---|
| Web canvas or WebGL | Backing buffer versus CSS size, device pixel ratio, smoothing, texture sampling and resize behavior |
| Godot | Canvas texture filtering, viewport scaling, sprite offsets, frame timing and terrain import |
| Unity | Consistent pixels per unit, texture filtering, atlas packing, pivot conversion and camera rounding |
| Other engines | Confirm the loader's actual atlas schema, animation clocks, layer order and coordinate conventions before batch export |

## Pass conditions

Check unique IDs, frame bounds, alpha, durations, expected facings and missing dependencies automatically. Compare every changed family at native and scaled sizes. Play one full loop across a camera boundary and a level transition. Reimport after changing one source frame. Confirm unaffected IDs and contacts remain stable. Compare before and after at the same timestamp.

Use the [test policy](../testing/index.md). If the engine or target is missing, run available file and metadata checks, record runtime verification as pending and continue independent tasks. Ask only for the missing check before closing that milestone.
