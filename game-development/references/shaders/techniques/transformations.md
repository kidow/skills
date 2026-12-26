# Coordinate transformations

How can a moving rune or sweep rotate around a stable pivot?

**Inputs** — Pivot, angle in radians, axis convention, scale floor.

Translate sample coordinates to the pivot, apply the inverse of the intended visual rotation and scale, then restore the pivot. Keep transformation order explicit. Maintain separate coordinates for stationary UI text.

**Inspect** — Mark the pivot, rotate a quarter turn and inspect handedness, aspect, clipping and reset. Reject zero or negative scale unless mirroring is deliberate.

**Cost and fallback** — Compute constant sine and cosine outside the fragment stage or rotate the mesh. Bake discrete sprite directions for pixel art.

See [The Book of Shaders, chapter 08](https://thebookofshaders.com/08/) for the underlying idea. Use [independent implementation](../licensing.md) and [the engine checklist](../engine-porting.md).
