# Palette-bound sprites and distortion

[coordinates](../techniques/coordinates.md) · [patterns](../techniques/patterns.md) · [colors](../techniques/colors.md) · [random](../techniques/random.md)

Quantize samples to logical texel centers before lookup. Change distortion in whole logical pixels. Use a stable dither cell and discrete approved ramp indices. Advance at the approved animation cadence.

**Controls and inspection order** — Virtual resolution, transparent index, ramp, pixel offset and frame rate. Inspect snapped UVs → index mask → composed frame.

**Regression and fallback** — Test native scale, integer zoom, atlas edges and slow pans. Compare against the approved family in [palette review](../../pixel-art/palette.md). Separate intentional rendered colors from source drift. Bake a cleaned sheet if sampling crawls.

Keep intermediate captures for representative, complex or problematic effects. Match seed, camera, inputs and tick. Use [engine-specific bindings](../engine-porting.md) and record the result in [Shader Lab](../../../scripts/usage.md#shader-lab).
