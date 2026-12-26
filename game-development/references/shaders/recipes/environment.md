# Shore foam and cloud cover

[coordinates](../techniques/coordinates.md) · [noise](../techniques/noise.md) · [fbm](../techniques/fbm.md)

Select a world-anchored field. For foam, gate two scrolling samples with a shoreline mask. Use depth only where the render path supplies it. For clouds, compare extra octaves against a second texture layer.

**Controls and inspection order** — World scale, wind, foam threshold, octave limit. Inspect shoreline → raw noise → gated coverage.

**Regression and fallback** — Pan across map seams, vary water height and inspect the far horizon. Measure full coverage. Try one looping texture and a static landing edge.

Keep intermediate captures for representative, complex or problematic effects. Match seed, camera, inputs and tick. Use [engine-specific bindings](../engine-porting.md) and record the result in [Shader Lab](../../../scripts/usage.md#shader-lab).
