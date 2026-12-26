# Route pressure and fairness

Use [all-pairs route analysis](https://www.redblobgames.com/pathfinding/all-pairs/) to identify likely bottlenecks. On small maps count shortest-path visits. On larger ones sample realistic origin and destination pairs, weighted by gameplay objectives. Record sampling seed, unreachable pairs and tie-breaking bias.

Compare team travel times to first contact, cover, resources and extraction. Remove a bridge or block a door to check fallback routes. Test asymmetric abilities and respawns. Compare baseline and revised layouts with the same pairs, scale and movement rules.

Separate predicted path pressure from observed player movement. Export comparable heatmaps and check actual match logs before changing a map. Confirm meaningful changes to balance or level direction with the owner.
