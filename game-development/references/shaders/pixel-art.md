# Pixel-aligned shaders

Use the approved virtual resolution, palette and animation cadence. Snap sample positions to texel centers and quantize displacement in logical pixels. Compare nearest sampling with the project's approved filtering. Anchor dithering deliberately in object or screen space.

Check integer zoom, camera scrolling, atlas borders and changing aspect ratios. Compare beside existing sprites, tiles and [pixel effects](../pixel-art/vfx.md). Reject shimmering, subpixel crawl and accidental colors. If the runtime effect breaks the style, bake and clean a sprite sequence.
