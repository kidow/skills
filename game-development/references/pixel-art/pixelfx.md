# PixelFX workflow

Use the [gallery](https://patch-gg.github.io/pixelfx/) to preview candidates, the [repository](https://github.com/patch-gg/pixelfx) to verify implementation and the [upstream skill](https://github.com/patch-gg/pixelfx/blob/main/skills/pixelfx/SKILL.md) as a working reference. Do not assume the plugin is installed. Inspect the chosen revision and its runtime requirements.

## Select, render, inspect, revise

1. Match the game event to a small set of effect IDs. Compare silhouettes at native scale. Record effect ID, revision, seed, palette, orientation, light intensity, intended duration and pivot. Keep the same seed while changing a single property.
2. In a prepared checkout use the upstream renderer. Example for a cold pulse:

```sh
node tools/render.mjs ice/frost-nova
node tools/render.mjs ice/frost-nova --sheet
```

3. Inspect the contact sheet, transparent PNG and JSON. Review first, peak, last and loop boundary frames. Verify bounds, frame durations, pivot and the actual playback speed. Recolor to the approved dark-to-light ramp. Replay over the real environment and compare with [effect visibility criteria](vfx.md).
4. For a custom effect, keep original code separate from vendored files. Render variants in the same scene. Keep the chosen recipe and credits. Recheck after upgrading the upstream revision.

## Runtime choices

- For a JavaScript game, prototype the library's frame and effect API. Update with the expected time unit, clear transient buffers each frame, draw back effects, actors and front effects in order, then composite color and additive light. Measure cost at the intended internal resolution and peak concurrency.
- For other engines, start with a transparent sheet and Aseprite-style JSON. Map frame rectangles, durations and PixelFX pivot and loop metadata explicitly. Baked glow blends differently from a live additive buffer on bright backgrounds. Test another palette or a separate light pass.
- Distinguish an effect sheet from a complete acted sequence. Character-bound effects may contain the stock body. Inspect and regenerate for the approved silhouette. Treat pose and freeze metadata as timing references. Avoid applying a pause twice when gameplay already owns it.

The repository describes code and effects as MIT. Retain [license](https://github.com/patch-gg/pixelfx/blob/main/LICENSE) and [upstream notices](https://github.com/patch-gg/pixelfx/blob/main/NOTICE.md). The gallery's Patch Pixel font is excluded. Use approved project typography instead.
