# Cooldowns and item highlights

[coordinates](../techniques/coordinates.md) · [distance-fields](../techniques/distance-fields.md) · [transformations](../techniques/transformations.md) · [colors](../techniques/colors.md)

Map icon UVs to a centered aspect-correct domain. Drive an angle mask from remaining game time. Handle empty and ready explicitly. Clip a diagonal sweep to the item alpha and protect labels and focus rings.

**Controls and inspection order** — Progress, start angle, band width, sweep period. Inspect icon alpha → progress mask → accent.

**Regression and fallback** — Test zero, almost ready, disabled, pause, restart and a full inventory at the smallest scale. Use a static disabled icon and number if the per-item pass is too costly.

Keep intermediate captures for representative, complex or problematic effects. Match seed, camera, inputs and tick. Use [engine-specific bindings](../engine-porting.md) and record the result in [Shader Lab](../../../scripts/usage.md#shader-lab).
