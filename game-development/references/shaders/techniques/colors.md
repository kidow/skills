# Color ramps and compositing

How can one mask express a material without changing the gameplay cue?

**Inputs** — Ordered swatches, exposure, alpha mode, level or tint weight.

Assign a source ramp to normalized intensity. Decide which space performs interpolation and where conversion to display color occurs. Keep alpha convention consistent across shader output and blending. For indexed art select discrete stops from the approved role.

**Inspect** — Inspect transparent margins over black and white, extremes of the ramp and a grayscale capture. Test danger and friendly cues without relying on hue.

**Cost and fallback** — Use a small lookup texture or a pre-tinted sprite. Preserve accessibility symbols when glow is removed.

See [The Book of Shaders, chapter 06](https://thebookofshaders.com/06/) for the underlying idea. Use [independent implementation](../licensing.md) and [the engine checklist](../engine-porting.md).
