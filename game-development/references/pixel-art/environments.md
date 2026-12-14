# Layered backgrounds and scenery

Decide what the player must read while moving. Draw the playable silhouette first. Split sky, distant silhouettes, middle distance, walkable surfaces, foreground occluders and weather only where useful. Give each plane a palette range, contrast budget, scroll factors, repeat period and visibility rule. Keep important paths recognizable without motion.

## Original generator exercise

1. Make a sky ramp from approved colors. Generate one low-frequency ridge at integer x coordinates with a fixed seed. Quantize heights and simplify isolated pixels. Add larger hand-authored landmarks to break repetition.
2. For a repeating ridge choose periodic sampling or wrap coordinates through a circle in noise space. Test the last-to-first slope as well as color. A fixed seed alone does not make a texture seamless.
3. Generate far and near variants with distinct frequencies. Compute offsets from absolute camera position and snap once in the render grid. For a 12-pixel camera move, factors 0.25 and 0.5 shift scenery by 3 and 6 pixels in the opposite direction. Keep simulation coordinates independent.
4. Inspect stationary, slow pan, full-speed movement, reversal, teleport and level reload. Check exposed edges on wide screens. With reduced motion enabled, verify that depth and routes still read.

## Tool choices

- [FastNoiseLite](https://github.com/Auburn/FastNoiseLite) provides noise functions across languages and a [preview tool](https://auburn.github.io/FastNoiseLite/). Save algorithm, version, seed, frequency, threshold bands and sampling origin. It provides fields. The art pipeline must supply silhouettes, palette, cleanup and composition.
- [PixelPlanets](https://github.com/Deep-Fold/PixelPlanets) supplies Godot shaders for planet layers. Test engine compatibility, lighting, noise scale and animation loops. Check each port separately. Bake fixed frames for targets without the shader path.
- [PixelSpace](https://github.com/Deep-Fold/PixelSpace) is a specialized space-background reference. Its README permits game use but explicitly restricts standalone distribution or sale of generated images. Treat the code license and image terms separately. Resolve public source-tree or asset-pack distribution before adoption.
- Use [Pixelorama](https://github.com/Orama-Interactive/Pixelorama) for authored planes and selective cleanup. Its optional third-party [MCP bridge](https://github.com/abidoo22/Pixelorama-MCP) offers agent-driven drawing and layers. Review compatibility and plugin provenance first. Keep a plain source and export path that does not require a running bridge.

Review [tile boundaries](tilesets.md), [palette](palette.md) and [effects](vfx.md) together. Compare the player against the completed scene rather than judging each background in isolation.
