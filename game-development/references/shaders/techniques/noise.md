# Coherent noise

Does a dissolve or water surface need continuous variation?

**Inputs** — Frequency, amplitude, scroll vector, seed and threshold.

Choose the coordinate scale in game units. Blend stable lattice samples or use filtered noise textures. Animate the lookup coordinate instead of replacing the seed every frame. Keep a separate unwarped mask for critical edges.

**Inspect** — Inspect the raw field, cutoff and colored edge at fixed times. Test a stationary camera and a moving actor. Check seams at the loop boundary and unintended erosion of the warning region.

**Cost and fallback** — Compare one scrolling texture with computed noise under peak overlap. Remove decorative bands before reducing cue contrast.

See [The Book of Shaders, chapter 11](https://thebookofshaders.com/11/) for the underlying idea. Use [independent implementation](../licensing.md) and [the engine checklist](../engine-porting.md).
