# Seeded variation

How can repeated sparks differ while a replay remains readable?

**Inputs** — Seed, cell address, animation tick and variation bound.

Use a stable object or cell identifier and an explicit visual seed. Derive independent random streams for phase and size. Advance only on intended frames. Never use fragment output as the authoritative random source for loot or hits.

**Inspect** — Freeze seed and time, reload and compare. Look for banding and flicker during camera pan. Check target precision before assuming cross-device repeatability.

**Cost and fallback** — Prefer a small noise texture or CPU-generated attributes if precision is unstable. Avoid repeated hashes per channel.

See [The Book of Shaders, chapter 10](https://thebookofshaders.com/10/) for the underlying idea. Use [independent implementation](../licensing.md) and [the engine checklist](../engine-porting.md).
