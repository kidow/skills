# Pixel grid and art direction

Use [the shared art guide](../production/art.md) for comparison references. Define the camera and the player's reading distance before drawing. Measure the smallest detail that must communicate an action. A screen of enlarged pixels alone does not define a coherent style.

## Capture the target in one existing asset record

- Logical viewport, tile dimensions, reference character height, projection, origin and ground contact. Distinguish the frame rectangle from visible bounds and collision.
- Silhouette, head-to-body ratio, corner treatment, outline color and thickness, cluster shapes, allowable diagonals, highlight direction, shadow and texture density.
- Palette roles, transparency, material exceptions, ordered dithering policy and whether subpixel effects or smooth overlays are permitted.
- Camera sampling, supported display scales, letterboxing or expanded viewport, UI grid and [bitmap type](../typography/pixel-fonts.md). Verify native samples before allowing mixed resolutions.

Example: a 320 × 180 world using 16-pixel tiles shows 20 columns and 11.25 rows. Decide how to crop the partial row. A 24-pixel-tall actor can overlap the row behind it. Sort by feet and test passage under a canopy. These are exercise values.

## Compose the approval clip

Use a repeatable camera path. Show idle, crossing a tile boundary, passing behind scenery, changing direction, a brief pickup effect and a return to idle. Keep ordinary gameplay speed. Also show one contact sheet with a common baseline. Inspect the actor against the brightest and darkest background, during scrolling and at effect peak. Include a quiet frame for comparison.

If the actor disappears into a wall, compare value groups and silhouette before adding outlines everywhere. If detail crawls, inspect camera rounding and filtering before redrawing. Save the approved source scale, clip and exceptions in the existing record. Apply the same review to the smallest new icon.
