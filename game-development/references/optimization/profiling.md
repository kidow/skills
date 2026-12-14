# Locate the limiting interval

1. Follow [measurement setup](../testing/performance.md). Freeze build, device, resolution, preset, frame limiter, seed, save and input route. Record a quiet section, normal play, peak, transition and recovery separately. Preserve the duration and count of samples. Compare like thermal and cache states.
2. Collect presented intervals when available. Record average FPS as frame count divided by elapsed seconds, P50/P95/P99 frame times and count and longest streak of intervals over the agreed budget. State percentile convention. If reporting 1% low, define it explicitly, for example 1000 divided by the mean of the slowest 1% of intervals in ms, rounding the count up. Do not equate this with reciprocal P99.
3. Mark the worst interval and nearby events. Compare main thread, workers, rendering submission, GPU, I/O, allocation, waits and presentation. A waiting thread may be downstream of another bottleneck. Identify the critical path before changing code.
4. Try one reversible diagnostic on the same workload. Lower internal resolution to probe pixel cost, replay frozen actor state to probe simulation, prewarm assets to probe first use or hide a UI layer to isolate redraw. Verify the work actually stopped. Restore normal settings before validation.
5. Save a short trace around the finding. Measure instrumentation overhead and repeat in a release-like build with expensive tracing disabled. Use [regression checks](regression.md).

Example: 99 frames at 16 ms and one at 120 ms give nearest-rank P99 of 16 ms. Report the stall separately. For short captures show actual outliers rather than relying on unstable tails. Frame intervals cannot establish input-to-display latency. Report the timing endpoints actually measured.
