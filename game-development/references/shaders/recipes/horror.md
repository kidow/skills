# Flashlight falloff and interference

[coordinates](../techniques/coordinates.md) · [shaping-functions](../techniques/shaping-functions.md) · [random](../techniques/random.md) · [noise](../techniques/noise.md)

Project a stable visibility cone from the authoritative light. Modulate an outer band with slow noise. Quantize sparse interference by game tick and mask out prompts. Provide independent motion and flash reduction.

**Controls and inspection order** — Inner clear radius, falloff, interference density, jitter ceiling. Inspect clear region → interference mask → final contrast.

**Regression and fallback** — Replay a threat entering the cone under low and high settings. Confirm the same warning time and readable subtitles without flicker. Reduce distortion and keep a stable silhouette.

Keep intermediate captures for representative, complex or problematic effects. Match seed, camera, inputs and tick. Use [engine-specific bindings](../engine-porting.md) and record the result in [Shader Lab](../../../scripts/usage.md#shader-lab).
