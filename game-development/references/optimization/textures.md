# Texture residency

## Isolate

Inventory actual resident formats, dimensions, mip levels, array layers and simultaneous copies. A 2048 square RGBA8 base image uses 16 MiB before extra levels or staging.

## Test one intervention

Match resolution to projected coverage. Test target-native compression, streaming and mip selection. Keep sharp UI, masks, normal data and color textures in separate policies.

## Verify

Inspect alpha fringes, banding, distant shimmer and sudden camera turns. Measure GPU memory and decode stalls separately from compressed download size. Compare [matched runs](regression.md) and report tradeoffs.
