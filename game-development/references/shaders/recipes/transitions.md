# Scene wipes and dissolves

[coordinates](../techniques/coordinates.md) · [shaping-functions](../techniques/shaping-functions.md) · [noise](../techniques/noise.md)

Drive progress from the scene owner. Generate a reveal field, apply a monotonic cutoff and optionally shade a narrow moving edge. Force fully covered and revealed endpoints. Release old textures after the transition completes or cancels.

**Controls and inspection order** — Progress, softness, noise amount, origin. Inspect reveal field → binary mask → edge composite.

**Regression and fallback** — Interrupt loading, resize the viewport and retry. Check input ownership and old-frame leakage. Prefer a plain fade to holding two large render targets when memory is constrained.

Keep intermediate captures for representative, complex or problematic effects. Match seed, camera, inputs and tick. Use [engine-specific bindings](../engine-porting.md) and record the result in [Shader Lab](../../../scripts/usage.md#shader-lab).
