# Prepare a runtime copy

Leave the editable source intact. For a comparison-only sample stop at the source and preview unless runtime work was requested. For a game asset profile an actual imported baseline before choosing changes.

| Observed cost | Trial on an export copy | Reject when |
|---|---|---|
| Many submissions | Instance repeated tiles or group static parts by material and visibility region | Culling worsens or interactive pivots disappear |
| Dense distant geometry | Test simplified LODs at measured screen coverage with hysteresis | Silhouette pops or animation collapses |
| Texture pressure | Reduce low-priority maps, use target compression and mip-safe padding | Seams, shimmer or lost gameplay cues appear |
| Shadow or shader cost | Simplify distant casters and bake static detail | Moving lights or readable depth break |
| Collision overhead | Use simple proxies and separate triggers | Traversal, contact or selection changes |

Compare one change at a time on the same camera path, device, build settings and instance count. Record frame time, memory and visible artifacts against the [performance budget](../optimization/performance-budget.md). Count exported triangles after modifiers. Check submitted draws in the engine. Source part count alone cannot predict cost.

For example, a roof authored as hundreds of tiles can retain silhouette tiles at the edges and use a baked surface farther away. Compare against instancing before committing. Recheck [visibility and shadows](../optimization/rendering-3d.md) and [acceptance](validation.md).

Optional reference: [game optimization](https://github.com/EL4CTEO/blender-skills/tree/ab56338e2c785a959d99fbaf31424e3dbae301fd/skills/blender-game-optimization).
