# Geometry, visibility and shadows

## Isolate

Compare visible primitives, depth complexity, material passes, shadow casters, skinning and culling cost along a fixed camera path.

## Test one intervention

Test frustum rejection, spatially bounded instances and mesh locality. Evaluate occlusion only with real blockers. Compare LOD by projected size with hysteresis.

## Verify

Cross each boundary both ways. Inspect silhouette, popping, shadow discontinuity and animation seams. Keep collision and interaction independent of visual LOD. Compare [matched runs](regression.md) and report tradeoffs.
