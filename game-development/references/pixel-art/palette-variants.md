# Palette variants and changes

## Authoring boundaries

The dashboard diagnoses and records. It never recolors assets, approves variants or writes a game file. The production agent follows the ownership rules below.

- For new assets made during the current task, correct unintended off-palette pixels automatically in the editable source or generator. Map colors by material, role and value step. Preserve alpha, silhouettes, frame timing and reserved cues. Check the changed mask at native scale and replay movement. Avoid blind nearest-color replacement. If a repair changes the direction or is ambiguous, ask before adopting it.
- For existing assets, keep the original and its references intact. Create a separate corrected candidate and show original, proposal and pixel difference at the same scale. Obtain approval before replacement. Rerun the affected checks and update dependent exports.
- Intentional differences require a documented reason and approval. Use an exact asset exception for an isolated accent. Use a named family variant for a repeatable change. Changing the approved role system requires owner review. An unreviewed exception cannot expand the whole palette.

## Variants

For a winter forest, pair the base bark ramp with a cooler ramp of the same length and value order. Keep pickup and enemy cues stable. Test bright snow, a shaded doorway and animation against both. For team variants also provide shape or pattern cues. Compare day, night, weather, damage flashes and team colors only when used. Record the real comparison or why no variants apply. Put the union of approved source colors in the selected local snapshot. Preserve an upstream file separately when deriving a custom palette.

Bind each map's active family to its exported biome observation. Keep source tiles tied to their own families even when a runtime tint changes the result. After changing a shared sheet revisit the linked maps. Check tile joins, parallax, collision visibility, target identification and HUD legibility.

## Composited output

Keep lighting, bloom, fog, transparency, antialiasing and shader color changes separate from source tolerances. Record synchronized before and after captures with the same camera, exposure, time, input and build. In Shader Lab check any newly visible colors against the intended effect, gameplay cues, performance fallback and motion comfort. Compare video manually or supply representative static PNGs. A count cannot verify intent or visibility.

Use [Accessibility](../../scripts/usage.md#accessibility) for actual gameplay barriers. Repeat the critical pair checks on the final frame, including overlapping UI. If a flash hides the only hit warning, change the presentation and retest even when the original sprite passes every color check.
