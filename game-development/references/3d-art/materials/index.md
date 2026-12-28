# 3D material production

Use this route when creating, adopting or revising a surface. Preserve working materials in existing projects. Start with the actual camera distance, lighting, asset family and target budget. A reference study stays outside production review until selected. Use one [Materials record](../../../scripts/usage.md#materials) for each adopted recipe or independently reviewed variant, with the maps attached to it. Reuse one record for repeated placements.

## Choose a source

| Situation | First experiment | Decide from |
| --- | --- | --- |
| Terrain, repeated background, modular walls | Try [Matsynth](matsynth.md) on one representative patch. Inspect a repeated grid and the camera's longest sight line. | Visible repetition, scale, art fit, time to vary, memory |
| Close-up, signature object or central location | Compare a procedural candidate with a [licensed scan](../../assets/catalogs/textures.md) and a direct art pass on the same mesh. Document inaccessible options. | Silhouette, recognizability, surface response at play distance, usage rights and adaptation effort |
| Hand-painted, stylized or palette-limited game | Start from the approved swatch. Simplify grain, value range, specular response and frequency before adding detail. | Preserve intentional shapes, palette and visual hierarchy |
| Reactive or changing surface | [Bake](pbr-workflow.md) stable layers by default. Compare an engine shader and localized runtime generation only if interaction matters. | Response time, fairness, persistence, quality, minimum device cost and fallback |

## Approval and delivery

- During the existing [art review](../../production/consistency.md), show one representative swatch and an applied scene per family alongside the existing model comparison. Record the owner decision once as an art sample in the Design System. A Blender study can guide selection. The final delivery needs a separate real engine check.
- Reuse the approved family for matching new surfaces. Correct new variants and compare them again. Preserve existing assets and request approval before replacement. Ask one question at a time when a baseline changes or a comparison is ambiguous. Record the approval and reason for each intentional departure.
- Keep [procedural inputs](procedural-materials.md), [weathering](weathering.md) and [validation](material-validation.md) local to the project. Include [dynamic surfaces](../../shaders/dynamic-surfaces.md) only when needed. Review tool use, licensing, code adoption and distribution separately.
- Keep original meshes, editable Blender sources, recipes and runtime files separate. Use [3D delivery scope](../validation.md) to distinguish a comparison study from a game-ready asset.
