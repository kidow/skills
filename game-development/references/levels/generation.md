# Procedural generation

Write invariants before choosing an algorithm. Use a room graph for controlled sequencing, a grid for neighborhood constraints or authored chunks for consistent traversal. Record generator version, seed, content version and separate streams for topology, decoration and rewards.

Generate a valid start-to-exit spine first. Place keys before locks, reserve reachable recovery points and bound distances between required resources. Add loops and optional spaces. Validate after collision and decoration pass. Bound retries and provide a verified fallback instead of an infinite reroll.

For each failing case retain seed, action sequence and smallest invalid graph. Sweep a recorded seed range and report failures, fallback frequency, path-length distribution, branch count and empty stretches. Replay failures after fixes. Sample playability with the real controller. A reachable cell graph alone cannot prove a timed jump or readable room.
