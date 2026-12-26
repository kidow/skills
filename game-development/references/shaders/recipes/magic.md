# Runes, shields and spell dissolves

[distance-fields](../techniques/distance-fields.md) · [transformations](../techniques/transformations.md) · [patterns](../techniques/patterns.md) · [noise](../techniques/noise.md)

Build the silhouette first. Rotate only interior motifs. Offset their phase from a cast seed and erode the rim with low-amplitude noise. Drive opacity from charge and cancel events.

**Controls and inspection order** — Radius, angular repetition, spin, noise amplitude, charge. Inspect a plain ring → repeating glyph mask → colored rim.

**Regression and fallback** — Pause mid-cast, restart and overlap friendly and hostile fields. Count overdraw and check that team shapes survive without glow. Bake the inner ornament while retaining a live outer radius.

Keep intermediate captures for representative, complex or problematic effects. Match seed, camera, inputs and tick. Use [engine-specific bindings](../engine-porting.md) and record the result in [Shader Lab](../../../scripts/usage.md#shader-lab).
