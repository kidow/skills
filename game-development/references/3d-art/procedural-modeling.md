# Sculta blockout to Blender finish

Prefer this local path for repeatable rigid geometry. Check the available [Sculta release](https://github.com/wrong-nebula/sculta/releases), CLI help and [format behavior](https://github.com/wrong-nebula/sculta/blob/main/docs/reference/language-and-formats.md) before use. If unavailable, retain the same dimensions and generate a named Blender blockout directly. Identify which path actually ran.

## Construct and inspect

1. Keep the parameter generator, evaluated Sculta-Pipe file, CLI version and seed. Give parts semantic IDs derived from module and location. Keep material names stable across regeneration. Test one module before generating a street.
2. Build massing, openings and structural supports first. Use boolean cuts for true openings. Keep movable pieces, trim and repeated units separate. Check minimum wall thickness, coincident faces and gaps after cuts.
3. In a fresh output directory with an existing trusted CLI, the 0.4.7 workflow for a multi-part source is:

       sculta eval --strict --scene --out base.glb --render preview.png < inn.sculta

   Check the exit status, per-solid diagnostics, part list, bounds and preview. Omitting --scene can leave only the last part. Compare expected groups and visible materials after import. A closed solid may still intersect another or obstruct a doorway.
4. Import the untouched GLB into a clean Blender collection. Confirm scale, orientation, material values and pivots. Render the baseline using the [comparison setup](validation.md). Duplicate into a finish collection and exclude the base from final renders and exports.

## Finish without losing editability

Weld only intentional seams within a part. Preserve hard edges, UV seams and separate mechanisms. Dissolve unnecessary coplanar edges on a copy before beveling. Fit bevel width to local thickness, check narrow edges and repair shading. Add [surface detail](materials.md), accents and lights last. Store the editable Blender scene separately. Regenerate changed modules in a staging collection and transfer reviewed finishes by stable ID. Never round-trip a finished rig or animation through Sculta.

For an inn, build roof pitch, tile rows, beams, masonry, frames and barrels procedurally. Add a relief sign, warm lanterns, foliage and weathering in Blender. Retain editable shingles in the master and evaluate instancing or a baked roof for the [game export](optimization.md).
