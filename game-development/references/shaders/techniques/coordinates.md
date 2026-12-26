# Coordinates and uniforms

Which surface should hold the effect when the camera moves?

**Inputs** — Camera, texture rect, resolution, aspect, time and seed.

Use sprite-local UVs for damage, world coordinates for shared ground and viewport pixels for an overlay. Subtract the intended origin. For a screen-space circle divide both centered axes by the same length. Bind time to the gameplay clock for a telegraph.

**Inspect** — Inspect an XY gradient at portrait, wide, cropped atlas and integer pixel scales. Freeze time, pan, then resume. Verify the mask stays on its owner.

**Cost and fallback** — Precompute per-draw transforms. Use a local sprite when full-screen work is unnecessary.

See [The Book of Shaders, chapter 03](https://thebookofshaders.com/03/) for the underlying idea. Use [independent implementation](../licensing.md) and [the engine checklist](../engine-porting.md).
