# Pixel export and runtime checks

From the game root use the absolute skill path. The optional local checker reads a [profile](specification.md) and one or more static PNGs. It requires Python 3.9+ and Pillow. When Pillow is unavailable, inspect dimensions, palette indices, alpha and grid alignment in the editor and mark automation unrun. Never install dependencies silently.

    python3 SKILL_DIR/scripts/check_pixels.py art/actor.json build/walk.png build/run.png

- Exit 0 means all supplied files passed the declared checks. Exit 1 means a mismatch. Exit 2 means invalid input or missing support. Each issue includes a count and the first offending image coordinate where applicable.
- Use untrimmed sheets without gutters. The expected width is cell width × columns × block size, likewise for height. For exact enlargements each aligned block must have one visible RGBA value. At block size 1 no block structure can be inferred. Hidden RGB is ignored. This cannot prove a natural grid, correct poses or consistent perceived size.
- Check each source family against its own allowed colors and alpha. Separate glow, fog and postprocessing. A palette violation near an edge may indicate smoothing. Inspect it before editing. Never expand the palette automatically to pass a test.

## Visual acceptance

Compare a native contact sheet, overlay of pivots and a normal-speed [imported clip](engine-integration.md). Check silhouette height against matching poses, contour weight, shading, missing details, foot contact and timing. Inspect [light changes](lighting.md), slow [camera pans](rendering.md) and peak effects. Recheck grayscale visibility and text at the smallest supported display. Use the [readability route](../routing/specialists.md) for unresolved overlaps.

Record the asset revision, profile, result and any failing frame in the existing [consistency record](../production/consistency.md). Fix and rerun affected checks. Preserve existing assets pending replacement approval. Leave missing runtime evidence unverified even when every file passes.
