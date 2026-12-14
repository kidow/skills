# Performance measurement

Use [approved targets](../optimization/performance-budget.md), [profiling](../optimization/profiling.md) and the [comparison record](../optimization/templates/comparison.md) for repeatable tests.

Pick representative low and target devices and a fixed scenario with a quiet interval, peak activity and a transition. Record build mode, resolution, quality preset, refresh rate, power state, thermal conditions and profiler overhead. Separate cold startup from warmed runs.

Use the game's frame target to compute the budget in milliseconds as 1000 divided by target FPS. Measure frame time percentiles, long frames, input latency, loading time, CPU and GPU work, peak and retained memory. Capture energy and thermal behavior on supported hardware. Do not infer battery drain from desktop timing.

Repeat the same route before and after a change. Identify the slowest interval and isolate the limiting subsystem. Verify the fix in a release-like build and inspect visual trade-offs. Report missing counters and unapproved budgets as unknown. Use [stress tests](stress.md) for sustained pressure.
