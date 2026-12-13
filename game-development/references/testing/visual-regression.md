# Visual and motion regression

Use the [approved reference set](../production/consistency.md). Match scene, state, camera, viewport, device scale, language, font readiness, seed and animation time. Capture the old and changed build under identical conditions. Keep separate baselines where rendering environments differ.

Compare full frames and affected regions. Inspect layout bounds, text clipping, safe areas, occlusion, contrast, missing assets, focus and style details. Use timed sequences for transitions, flicker and dropped effects. Mask only justified nondeterministic regions and review them separately. Never hide an affected control behind a mask.

Preserve before, after and difference evidence for discrepancies. Check at intended play size. Correct unintended drift and rerun. Follow existing approval rules for changes to the reference or ambiguous differences. Do not replace a baseline merely to make a check pass.
