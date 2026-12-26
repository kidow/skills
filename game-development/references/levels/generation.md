# Procedural generation

Compare [terrain generation](../algorithms/procedural-terrain.md) and [map pressure](../algorithms/map-analysis.md) using actual generator outputs in Algorithms.

## Approve the generator and four representative outputs

Build a preview generator before production integration. Describe its rules, allowed variation, difficulty targets, reward budgets and recovery behavior. Generate a wider sample, then choose four distinct reproducible seeds that show typical and contrasting layouts. Explain the selection and disclose failures separately. Present all four annotated maps at a comparable scale, labeled with seed and generator version. Mark required paths, locks, optional branches, rewards and exits.

Ask the owner to approve the rules and all four examples as a set. These are examples of acceptable variation, not four alternatives from which to choose one. Record the approved rules, versions, seeds and previews. Keep those seeds as regression cases. Reopen approval when the rules or accepted range changes.

## Validate subsequent maps automatically

Within the approved rules, generate subsequent layouts without individual approval. Run [progression checks](validation.md) on every generated map before use, including consumable keys, one-way transitions and recovery from reachable dead ends. Reject invalid layouts. For distribution checks, compare a recorded seed sweep with the agreed difficulty and reward ranges. Report outliers, including route cost, challenge density and rewards reachable before each required gate. Treat these metrics as difficulty estimates and confirm perceived difficulty through playtesting.

Write invariants before choosing an algorithm. Use a room graph for controlled sequencing, a grid for neighborhood constraints or authored chunks for consistent traversal. Record generator version, seed, content version and separate streams for topology, decoration and rewards.

Generate a valid start-to-exit spine first. Place keys before locks, reserve reachable recovery points and bound distances between required resources. Add loops and optional spaces. Validate after collision and decoration pass. Bound retries and provide a verified fallback instead of an infinite reroll.

For each failing case retain seed, action sequence and smallest invalid graph. Sweep a recorded seed range and report failures, fallback frequency, path-length distribution, branch count and empty stretches. Replay failures after fixes. Sample playability with the real controller. A reachable cell graph alone cannot prove a timed jump or readable room.
