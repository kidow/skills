# Hit feedback and danger rings

[distance-fields](../techniques/distance-fields.md) · [shaping-functions](../techniques/shaping-functions.md) · [colors](../techniques/colors.md)

Project the engine radius onto the ground, isolate a band, then apply a short envelope driven by the attack clock. Reserve an unchanged boundary beneath sparks. Remove the visual and collision separately on cancellation.

**Controls and inspection order** — Radius, warning lead, active frames, recovery, brightness cap. Inspect range mask → active band → impact.

**Regression and fallback** — Compare misses, hit, interrupt and two overlapping bosses against hitbox debug at the same tick. A static ring must show the same safe area without additive flashes.

Keep intermediate captures for representative, complex or problematic effects. Match seed, camera, inputs and tick. Use [engine-specific bindings](../engine-porting.md) and record the result in [Shader Lab](../../../scripts/usage.md#shader-lab).
