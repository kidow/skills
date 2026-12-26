# Distance fields and masks

Where is the visible boundary of a shield, ring or cooldown?

**Inputs** — Center, radius, band width, feather and aspect.

In a common unit, subtract the radius from distance to the center. The zero contour is the boundary. For a ring take absolute distance to that contour and subtract half the band width. Keep the sign consistent for cutouts and unions. Use a positive edge width in the same unit.

**Inspect** — Show signed regions, then the thresholded mask. Compare the contour to the engine hit debug overlay. Test zero radius, smallest sprite, near and far zoom and offscreen clipping.

**Cost and fallback** — Limit shading to a tight quad. Use a precomputed distance texture for detailed shapes or a static outline on weak devices.

See [The Book of Shaders, chapter 07](https://thebookofshaders.com/07/) for the underlying idea. Use [independent implementation](../licensing.md) and [the engine checklist](../engine-porting.md).
