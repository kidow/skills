# Shaping functions

How should a warning ramp up, hold and disappear?

**Inputs** — Start, impact and end time, edge width and peak intensity.

Convert game progress to a clamped unit interval. Shape attack and release independently with ordered smooth thresholds. Keep a visible plateau through the active window. For a hard edge use an explicit threshold instead of equal smooth endpoints.

**Inspect** — Compare zero duration, just before impact, impact, cancellation and late frames. Ensure no negative base enters a fractional power. Test reduced motion.

**Cost and fallback** — A linear fade or baked opacity curve often replaces repeated powers. Preserve the warning lead time.

See [The Book of Shaders, chapter 05](https://thebookofshaders.com/05/) for the underlying idea. Use [independent implementation](../licensing.md) and [the engine checklist](../engine-porting.md).
