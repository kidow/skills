# Compare, export and verify

## Choose the delivery scope

- Standalone comparison sample: deliver editable sources, the base model when available and previews. Include the Sculta recipe and Blender finish when used. Stop before game export and engine setup. Label the sample as a preview. It cannot close a production approval.
- Game asset: keep an editable master and a distinct runtime export. Use the target project's importer and format. Retain meaningful dependencies, exporter settings, build identity and evidence. Verify the exported file in the actual engine.

## Capture representative evidence

For each initial family representative render the saved base and finish from the same camera, projection, framing, resolution, exposure and neutral lighting. Use the same renderer for both. Label added practical lights, postprocessing or changed settings. A native Sculta preview is useful for geometry inspection but cannot isolate finishing differences across renderers.

Include a short full turn around a fixed pivot with a stable camera distance. Show the rear, underside where visible, and relevant contact or deformation poses. For production also show actual gameplay at target scale with neighboring assets, representative lighting and UI. Include the set in the [existing approval](index.md). If footage or engine access is missing, identify the missing evidence and leave that gate open. Continue independent work and request only necessary confirmation before closing the stage.

## Verify every changed export

1. Inspect bounds, orientation, pivots, scale, face direction, degenerate geometry, unintended intersections and shading. Require closed surfaces where the part is meant to enclose volume. Exempt intentional cards and open surfaces explicitly.
2. Export selected runtime objects only. Exclude reference planes, preview floors, duplicate bases, cameras, control rigs and studio lights. Check material dependencies and missing files in a clean import.
3. Compare the imported asset with the approved camera view. Exercise placement, interaction, collision, sockets, animation and LOD transitions as applicable. Test the packaged scene on a supported target. Keep untested targets explicit.
4. Record results and evidence in the [existing record](../production/consistency.md). For failures retain the offending view or frame and reproduction steps. Correct the source and repeat the affected checks.

Optional references: [asset QA](https://github.com/EL4CTEO/blender-skills/tree/ab56338e2c785a959d99fbaf31424e3dbae301fd/skills/blender-asset-qa) and [export workflow](https://github.com/RobLe3/cc-blender-skill/tree/a2634b588e80265e796aa53f8ab178d75105c2af/plugin/skills/blender-export).
