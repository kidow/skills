# Pixel effects in context

For combat, compare [OpenFX](openfx.md), [PixelFX](pixelfx.md) and hand-authored alternatives on the same actor and action. Check for a duplicated weapon, a detached projectile or a second impact when the clip repeats.

For GPU effects follow [pixel-aligned shaders](../shaders/pixel-art.md) and compare runtime output against a baked alternative in [Shader Lab](../../scripts/usage.md#shader-lab).

Name the event and the information the player needs. A pickup should confirm collection even if particles are suppressed. Define event ID, attachment, front or back layer, footprint, palette ramp, timing, repeat policy, priority and maximum concurrent instances. Link optional sound or haptics to the same event.

Use [PixelFX](pixelfx.md) when its scale, silhouette and timing fit. For a deliberately sparse style, draw original indexed frames or a small deterministic emitter. For environmental loops specify wrapping, camera-relative motion and density. For UI feedback use the [interaction rules](../production/motion.md) and [notification hierarchy](../ui/notifications.md).

## Prototype a pickup

1. Start with an approved item silhouette. Sketch a brief anticipation cue, a bright cluster at collection and a smaller trailing shape. Keep the gameplay award independent of animation completion.
2. Place the effect behind and in front of the subject as needed. Check occlusion, actor direction, camera movement, position after despawn and reduced effects. Preserve the confirmed count even when the animation is canceled.
3. Compare identical seeds and action timing on dark, bright and patterned scenery. Inspect one event, a burst and sustained overlapping spawns. Use a fixed particle budget and drop low-priority decoration first.
4. Trigger pause, retry, scene change and a reused instance. Check for duplicate rewards, stale glow, stray sound and leftover state. Restore the previous visual baseline after recovery.

Record approved peak coverage and recovery alongside the source. If feedback is unclear, revise the shape or timing before increasing brightness or adding screen movement.
