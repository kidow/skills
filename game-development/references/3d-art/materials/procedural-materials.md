# Repeatable surface recipes

Start with the existing [modeling workflow](../procedural-modeling.md). Freeze the mesh, camera, exposure, lighting and color transform before comparing variants. Separate large material boundaries, medium wear and fine grain. A seed changes the sample. It cannot fix an incorrect unit scale.

1. Define the surface footprint and texel budget. For a 2 m square sampled at 1024 pixels per side the source density is 512 pixels per metre. Estimate the closest screen footprint before increasing resolution.
2. Lock a seed per piece or region using stable IDs. Keep generation independent of traversal order. Vary only approved parameters. Save the driver, version, dependencies, palette, physical axes and unit conversion.
3. For a timber kit orient grain along the beam. Match grain across connected surfaces and show end grain on cuts. Use world coordinates for contiguous ground and piece-local coordinates for moving props. Check negative and nonuniform scales.
4. Compare a single tile, a 3 × 3 repetition and an assembled level. Look for identical knots, borders, horizontal bands, seams and new outlines that imply false interaction. Adjust macro variation before increasing fine noise.
5. Keep a stable set of baked variants where possible. Measure storage, cold start, upload cost and resident texture memory separately. Small recipe size does not predict runtime memory. Rebuild only affected outputs after a parameter change.
