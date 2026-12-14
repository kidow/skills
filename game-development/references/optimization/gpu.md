# GPU and submission

## Isolate

Capture the expensive pass and compare resolution sensitivity with draw count sensitivity. Separate CPU submission stalls from GPU execution.

## Test one intervention

Eliminate redundant passes, reduce covered pixels and state changes, then evaluate batching or instancing compatible draws. Preserve transparent ordering.

## Verify

Inspect GPU timings on target after capture. Check occlusion, blended edges and increased vertex or memory cost. A lower draw count alone cannot prove improvement. Compare [matched runs](regression.md) and report tradeoffs.
