# Cellular noise and Voronoi

How can ice, lightning or cracked armor form distinct cells?

**Inputs** — Cell size, point jitter, search radius and crack width.

Place a bounded feature point per cell. Check enough neighboring cells for the chosen jitter and track nearest and second-nearest distances. Their difference gives a useful stylized edge approximation. It is not an exact geometric distance to every border.

**Inspect** — Debug nearest IDs then the border mask. Compare against a larger reference neighborhood at cell corners, repeated edges, extreme jitter and movement.

**Cost and fallback** — Bound neighbor visits and avoid per-fragment searches for static cracks. Bake the border mask or use a tiled material.

See [The Book of Shaders, chapter 12](https://thebookofshaders.com/12/) for the underlying idea. Use [independent implementation](../licensing.md) and [the engine checklist](../engine-porting.md).
