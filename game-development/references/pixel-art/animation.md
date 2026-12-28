# Frame animation and sheet production

Define a clip by stable ID, direction, frame sequence, durations, loop range, pivot, contact events, interrupt points and final state. Use integer frame coordinates and explicit time units. Keep movement simulation independent from sprite timing. Align with the [motion guide](../production/motion.md).

## Produce the smallest meaningful loop

- Draw key poses and contact points first. For a walk, mark which foot is planted. Compare displacement of that foot in world space against movement speed. Check relation to shadows and carried props.
- Add breakdown poses selectively. Prefer longer holds or clearer silhouettes over automatically inserting interpolated frames. Compare idle and walk entry at the same ground line. Check mirrored accessories and overlap order.
- Render a labeled contact sheet on a fixed grid, then a normal-speed clip and a frame-step view. Inspect the last-to-first transition. Test both facing changes and canceling near a gameplay event.
- Keep frame durations during packing. An example loop of 80, 120, 80 and 120 ms lasts 400 ms. A uniform 10 fps export changes its rhythm even though the total remains the same. Validate the importer before flattening timing.

## Tools and repeatability

For new characters use [Microsprite offline](microsprite.md) to preserve layer cels and variable holds through export, Asset Library playback and target-engine checks. Keep the original workflow for existing animations.

[Pixelorama](https://github.com/Orama-Interactive/Pixelorama) provides layers, timeline, onion skinning and tags. Check its [CLI manual](https://pixelorama.org/user_manual/cli/) and the installed build. For an existing project, adapt this export example to the actual executable and an unused output path.

```sh
pixelorama --headless --quit -- --export --spritesheet --json --output build/walk.png art/walk.pxo
```

Verify the generated layout and metadata rather than assuming a particular engine schema. [LibreSprite](https://github.com/LibreSprite/LibreSprite) is an alternative GUI for onion skinning and manual frame cleanup. Preserve the native editable master. [spright](https://github.com/houmain/spright) is an optional CLI for sheet packing, pivot annotations and metadata templates. Test trim offsets and loader support for rotated frames before enabling packing optimizations.

Keep a versioned recipe with source order, output path, tool version and expected IDs. Verify [engine playback](engine-integration.md) after re-export. A successful file write is only the export step.
