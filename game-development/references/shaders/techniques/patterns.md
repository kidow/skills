# Repeating patterns

Which details repeat and which vary per tile?

**Inputs** — Repeat count, cell scale, offset, stagger and wrap period.

Scale a stable coordinate by density. Split it into a cell address using floor and an in-cell coordinate using the fractional part. Hash the address only for variation. For wrapped patterns use a shared integer period on both neighboring sides.

**Inspect** — Inspect cell IDs, then motif masks. Check negative coordinates, exact tile seams, animated scrolling and distant aliasing. Validate atlas padding.

**Cost and fallback** — Use mipmapped repeating art or simplify fine bands at distance. Keep actual collision tiles independent.

See [The Book of Shaders, chapter 09](https://thebookofshaders.com/09/) for the underlying idea. Use [independent implementation](../licensing.md) and [the engine checklist](../engine-porting.md).
