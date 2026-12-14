# Sprites, tiles and compositing

## Isolate

Compare visible sprites, texture switches, transparent overlap, dirty regions and tile rebuild time during scrolling.

## Test one intervention

Group compatible sprites by lifetime and material. Cache static planes and rebuild changed tile chunks including affected neighbors. Trim empty pixels while preserving logical pivots.

## Verify

Inspect atlas bleed, sorting, camera jitter, negative coordinates and partial updates at chunk seams. Follow [pixel import checks](../pixel-art/engine-integration.md) where relevant. Compare [matched runs](regression.md) and report tradeoffs.
