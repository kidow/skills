# Shader production

Register authored or modified shaders and effects critical to gameplay cues or performance. Skip ordinary stock materials. Use one [Shaders record](../../scripts/usage.md#shader-lab) per delivered source and its approved preset family. Never register every tutorial or rejected idea. Preserve existing artwork and compare changes in the same scene.

1. Specify the event, cue, footprint, camera, target devices and fallback. Explore [Shadertoy](shadertoy.md), then follow [rights review](licensing.md).
2. Compare a stock material or particle system, a baked texture or flipbook and a custom runtime shader. Favor the simplest option meeting feedback, variation, memory and frame targets.
3. Review [fundamentals](fundamentals.md), then choose [environment](environment.md), [combat](combat-vfx.md), [UI](ui-effects.md), [post-processing](post-processing.md) or [procedural texture](procedural-textures.md). Apply [pixel constraints](pixel-art.md) where relevant.
4. [Port to the engine](engine-porting.md), inspect the approved style in context and [profile](performance.md). Use Shader Lab for review. Do not use a browser preview as engine evidence.
5. Register a linked [algorithm](../algorithms/index.md) only for a material impact on rules, fairness or performance. For example, compare bounded ray steps against GPU time or sample noise at chunk seams. Use the same IDs and real captures.
