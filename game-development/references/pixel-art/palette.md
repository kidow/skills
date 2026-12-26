# Palette and material consistency

For a new direction use [Lospec research](lospec.md) and [palette selection](palette-selection.md). For changes follow [variants and exceptions](palette-variants.md). Keep the approved profile in the [local dashboard record](../../scripts/usage.md#palettes).

Choose [Pixelorama](https://github.com/Orama-Interactive/Pixelorama) for editable palettes or keep a versioned list of indexed colors in the generator. Derive the list from approved samples. Do not force every project into a fixed color count.

1. Name semantic ramps for background, actor, interactive object, effects and UI. Record each ordered swatch, transparent index where applicable and allowed alpha values. Share colors intentionally. Reserve recognizable signals for interactive states.
2. Describe each material with a small cluster sample at native size. Keep shadow direction consistent across a tile boundary. Use stable dither patterns on surfaces that move together. Check for shimmering on scrolling layers.
3. Map team, biome and time-of-day variants by role. Verify value order and recognizable silhouettes in every variant. Never rely on hue alone for essential prompts or state.
4. Before packing, scan visible source pixels against the permitted palette and alpha policy per family. Ignore unused RGB under zero alpha when counting visible colors. Separately inspect edge bleed after import. Flag newly introduced colors with asset, frame, position and count.
5. Compare rendered frames after lighting and compositing. Additive glow or tint may legitimately create new colors. Keep those exceptions out of the base sprite palette. Validate grayscale readability, color-independent cues, light and dark scenery and muted effects.

Example: an approved four-step cloth ramp changes from blue to amber. Preserve the four value roles and keep skin, outline and status indicators unchanged. Compare a masked pixel diff and a normal gameplay view before accepting the recolor.
