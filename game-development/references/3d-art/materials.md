# Surface treatment and baking

Choose a [material production route](materials/index.md) before baking. Use [Matsynth](materials/matsynth.md) for a first terrain or repeated background study and compare close-up candidates against scans and direct art.

Begin with the approved family swatches in neutral light. Compare material response under grazing light and the gameplay rig. Distinguish actual texture from highlights, shadows and emissive effects.

1. Check UV seams, orientation and checker distortion. Set texel density by projected size. Reserve unique space for unique bakes. Share mirrored or tiled regions only where direction and lighting allow. Check padding at the lowest expected mip level.
2. Align grain with each timber, vary roof tiles within approved hues and limit wear to exposed edges or contact. Compare a repeated kit from a distance before adding finer noise. Preserve the main shape when details disappear.
3. Retain editable procedural nodes in Blender. Bake unsupported effects to the target shader inputs using a duplicate export mesh. Inspect cage intersections, seams and hard edges. Treat base color as color and masks as data. Verify tangent convention, channel packing, transparency and emissive intensity in the target renderer.
4. Test a neutral and a lit export side by side. A glowing pane, a light illuminating nearby surfaces and compositor bloom are separate effects. Recreate only required effects in the engine. Do not bake a movable light into base color.
5. Compare imported memory and compression artifacts using [texture checks](../optimization/textures.md). Preserve source resolution separately.

Optional references: [materials](https://github.com/RobLe3/cc-blender-skill/tree/a2634b588e80265e796aa53f8ab178d75105c2af/plugin/skills/blender-materials) and [UV texturing](https://github.com/RobLe3/cc-blender-skill/tree/a2634b588e80265e796aa53f8ab178d75105c2af/plugin/skills/blender-uv-texturing).
