# Art, sound and runtime delivery

Before commissioning generated assets check [cost and retry rules](generation-costs.md). When replacing working proxies use [behavior-preserving replacement](asset-replacement.md).

Use [visual consistency](consistency.md) before production. For specific deliverables see [art production](art-production.md), [game screens](screens.md) and [animation and effects](motion.md). For soundtrack and cue production use [audio](audio.md).

Agree on a reference frame and sound sample before batch production. Record palette, value range, proportion, perspective, light direction, line weight, material treatment and prohibited motifs. Compare silhouettes at actual display size and inspect a crowded scene. For generated variations retain approved references, generation settings where available, provenance and review status. For procedural assets keep parameters and seeds. For purchased assets keep licenses.

Track source file, export preset, stable ID, dimensions, pivot, color space, compression, runtime path and owner. Keep editable masters outside shipped bundles. Test atlas padding and filtering at multiple scales, tile seams, mirrored pivots, skeleton compatibility and LOD transitions. Reimport one changed source and verify all consumers.

Use an animation state chart with blend, interruption, contact and recovery times. Place camera movement, effects, haptics, hit pause, slow motion and sound on the same timeline. Keep simulation, music and UI clocks explicit. Provide reduced-motion variants. Check repeated scene transitions, unskippable input locks and effects that hide essential cues.

For music specify intro, loop points, layers, transition rules and exits. For sound effects define priorities, variation, concurrency and mixing groups. Test muted play, repeated events, device changes and looping seams. Inspect [UI](ui-ux.md), [game feel](game-feel.md) and [runtime budgets](optimization.md) after final imports.
