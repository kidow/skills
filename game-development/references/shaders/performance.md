# Measure the actual effect

Follow the [GPU workflow](../optimization/gpu.md). Capture a bypass, normal case and worst overlap on the minimum target. Record build, device, resolution, active instances, frame budget, baseline and effect GPU milliseconds, and tail frame times. Separate cold compilation spikes from warmed runs. Include the first actual encounter in a packaged build.

Isolate fill cost by reducing resolution, then separately reduce steps, texture samples, passes and variants. For baked alternatives include memory, loading and animation bandwidth. Recheck overdraw and material batching.

Verify a fallback on the affected hardware. Reduce decorative layers first. Compare silhouettes, timing and contrast. Ask before changing fairness or essential cues. Record actual results even if the browser preview runs smoothly.
