# Performance regression

kovarex · Wube Software · Factorio

> smoke started to appear in our profiling again.

[Friday Facts 209, Optimisation is a way of life](https://www.factorio.com/blog/post/fff-209)

Smoke had already been optimized. Its cost became visible again after other systems got faster. A larger percentage of frame time alone does not establish a slowdown.

## Inspiration for this game

Which cost could reappear at peak load? Replay a dense battle on the same target with fixed camera, seed and settings. Compare the previous verified build and candidate after warm-up. Temporarily isolate particle work to test the suspected cause.

## Decide from evidence

Report frame-time percentiles in milliseconds, workload, absolute delta and approved budget. Check attack readability if reducing effects. If frame time improved and the share grew, document the new bottleneck without declaring a regression. Leave device claims open when only a simulator ran.

Adapt the example to the active game using the [decision workflow](index.md).
