# Derive a UI system from approved samples

Publish the shared roles, component states and runtime evidence in the [game design system](../design-system/index.md). Reuse the original decisions.

Follow [layout and type selection](../production/screens.md). During comparison keep tokens provisional. After both selections extract the smallest reusable set from the chosen screens. Store values in the existing theme and link the approved frame in the [consistency record](../production/consistency.md). Avoid duplicate values in per-screen notes.

| Decision | Record | Verify |
|---|---|---|
| Geometry | Reference viewport, alignment grid, gutters, spacing steps, corner shape, stroke and panel insets | Stretch a panel around short and expanded copy without distorting its corners |
| Surface | Fill, border, shadow direction, opacity, scrim and layer order | Composite over the brightest, darkest and busiest playable backgrounds |
| Meaning | Named roles for action, warning, gain, loss, selection, focus and unavailable | Pair color with labels, shape or pattern. Distinguish selected from focused. |
| Type | Approved role, fallback, scale range, line height and number alignment | Check actual localized glyphs, signs, units and line wraps |
| Icons | Canvas, optical bounds, baseline, stroke, padding, selected variant and label | Compare at shipping scale, with controller glyphs and with color removed |
| Feedback | State transition, interruption, sound, optional haptic and reduced variant | Repeated input ends in the same visible state as the model |

Example: map a purchase button and an upgrade button to the same primary-action style. Give each a distinct label and eligibility reason. Changing focus color should update both, including the disabled explanation view. Keep item rarity and interaction focus separate.

## Choose artwork by function

Follow the [art production workflow](../production/art-production.md). Combine methods within the approved visual language. Choose per asset and reuse existing components before creating variants.

- Use AI image generation for original painted icons, material textures and ornamental frames when the approved style calls for illustration. Supply the approved family sample as a reference. Keep labels, counters and interaction states on separate editable layers.
- Use SVG for scalable symbols, precise silhouettes and repeatable borders. Match the shared grid, optical weight and corner rules. If runtime vector support is limited, export at target scales and inspect the imported pixels.
- Use native engine controls for layout, hit areas, focus, dynamic fills and state transitions. Use nine-slice panels where fixed corners must survive resizing.

Example: combine a painted ornament, a vector currency symbol and a native purchase button with live price text. Test the longest localized label and every applicable state at shipping scale. Compare the assembled control and sibling controls against the approved frame for palette, edge weight, light direction, padding and visual hierarchy. Follow the [consistency review](../production/consistency.md) for mismatches before marking the asset complete.

## Production pass

1. Build a real widget specimen in the existing UI preview or development scene. Show default, focused, pressed, selected, unavailable, pending and error states only where meaningful. Bind representative short, long and missing values.
2. Reuse the component across one dense and one sparse screen. Split decorative borders from stretchable centers. Test pixel alignment, atlas edges, clipping, text scaling and hit areas after import.
3. Bind controls to game state and submit actions through game rules. Dispose listeners on close. Refresh changed values without rebuilding the full screen or resetting focus. Profile live updates on target hardware.
4. Compare against the approved sample at matching scale. Check spacing, stroke thickness, icon direction, shadow, sound and timing individually. Follow the existing approval policy for changes and preserved originals. Retest every affected screen after a shared token change.

Use [components](components.md) for behavior and [platform checks](platforms.md) for adaptation.
