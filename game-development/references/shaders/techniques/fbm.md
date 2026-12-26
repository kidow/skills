# Fractal Brownian motion and domain warping

Does an effect need detail at several scales?

**Inputs** — Octave cap, base frequency, frequency multiplier, amplitude falloff and warp strength.

Sum noise at increasing frequencies and falling amplitudes. Start with one octave and add one at a time. Normalize by the weight sum where stable thresholds matter. Test domain warping separately by offsetting the sampling coordinate with a bounded field.

**Inspect** — Compare one, two and four octaves under the same seed and camera. Inspect the smallest visible detail, temporal crawl, loop seam and visibility of targets behind fog.

**Cost and fallback** — Each octave adds work and a warp can evaluate several fields. Remove warping first, reduce octaves or bake a lower-resolution texture. Never let quality settings change visibility rules.

See [The Book of Shaders, chapter 13](https://thebookofshaders.com/13/) for the underlying idea. Use [independent implementation](../licensing.md) and [the engine checklist](../engine-porting.md).
