# From an approved sample to runtime art

Inventory required assets by walking the first playable scene and each distinct state, including empty, locked, selected, damaged, disabled and completed variants when relevant. Give each asset a stable ID, family, target dimensions or world units, pivot, source, runtime path and owner. Track planned, placeholder, produced, reviewed, integrated and verified separately. Never ship an unreviewed placeholder.

## Choose the authoring workflow

For [3D assets](../3d-art/index.md), choose the path by shape and gameplay role before applying the general defaults below. Include matched base and finish views, a turntable and in-game evidence in the existing initial production review. Keep comparison-only samples separate.

For [pixel art](../pixel-art/index.md), prefer reproducible code or CLI production with editable sources. Use GUI tools for precise refinements. Check third-party artwork separately from tool licenses before adoption.

Reuse approved source files and kits when they already cover the need. For missing art, choose between two preferred methods based on the constraints:

- Use AI image generation for illustrated characters, props and backgrounds. Supply approved references when authorized. Specify fixed attributes and permitted variations. Record the prompt, model version and available settings alongside the selected source.
- Use procedural generation for assets that need exact geometry, repeatable variants or seamless repetition, such as UI shapes, tile patterns and particle textures. Preserve the generator, parameters and seed where applicable. Test boundary cases and adjacent tiles.

If neither method meets the quality, schedule or technical constraints, document the gap and consider external assets. Verify the exact license, modification and redistribution rights, required credits and intended use through the [rights review](../compliance/review.md). Exclude assets with unresolved rights. Obtain approval before spending money or sharing private references externally.

Apply the same [visual comparison](consistency.md) to every method. An external asset must fit the approved family and scene. Never relax the baseline to accommodate it. A specialized skill such as image-style may help describe a direction but cannot approve a sample. Keep editable sources separate from exported files.

- **Characters and props.** Establish a neutral pose, proportions, front and side views, material swatches and asymmetric details. Use overlays of the approved silhouette for later poses. Check faces at actual gameplay size. Retain defining features when generating costume variants.
- **Pixel art and sprites.** Record the pixel grid, palette, outline treatment and sampling mode. Pack frames with explicit dimensions, padding, origin and duration. Inspect each frame over a fixed ground line and test the exported atlas at native and scaled sizes.
- **Tiles and environments.** Separate floor, collision, foreground and decorative layers. Create a small sample map with corners, seams, transitions, a doorway and adjacent interactive props. Compare repetition, occlusion and depth ordering from the player camera. Recheck navigation after changing silhouettes.
- **Icons.** Reuse a grid, optical bounds and corner system. Compare filled area and stroke against sibling icons. Test identification without labels at the smallest target size. Check transparent edges on contrasting surfaces.
- **3D assets.** Fix scale, axes, origin, texel density and shader family. Validate rest pose, skeleton names, joint limits, normals, texture channels, material slots, collision, LOD transitions and lighting after import. Inspect mirrored parts and moving joints from actual play angles.

Produce one complete imported example before multiplying content. For generated variations preserve inputs, version, settings and constraints. For every candidate apply the [comparison protocol](consistency.md). When a source changes, regenerate affected exports, validate references and inspect the actual runtime presentation before marking work complete.
