# Verify improvement without losing game quality

Freeze the last known good build and [target record](templates/budget.md). Use the same save, route, seed, duration, hardware and display configuration. Confirm comparable entity counts and gameplay outcomes. Warm up consistently and keep cold starts separate. Alternate repeated baseline and candidate runs to expose drift.

Compare like metrics in their original units and show per-run spread. For a nonzero baseline calculate relative change as (candidate minus baseline) / baseline. A frame time change from 20 to 16 ms is a 20% reduction. For zero baselines show absolute change. Keep individual stalls visible and investigate inconsistent samples. If change is smaller than observed noise, report inconclusive and repeat rather than claiming a win.

Distinguish a regression against baseline from missing an approved absolute budget. Check both even when average FPS improves. Recheck neighboring scenes and downstream costs. Preserve approved appearance, timing, gameplay, input and accessibility. Apply routine equivalent fixes under existing project rules. Escalate visible compromises to the owner before adopting them.

Use the [comparison record](templates/comparison.md). Reuse a short deterministic route for local and existing CI checks. Keep cross-machine comparisons diagnostic unless hardware is controlled. Retain concise results and detailed traces for failures and milestones. With missing target hardware run substitutes, mark the target unverified and continue independent work. Do not replace the baseline with a failing or unverified run.
