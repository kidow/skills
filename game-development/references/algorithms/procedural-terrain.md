# Terrain and regions

Use [noise-based maps](https://www.redblobgames.com/maps/terrain-from-noise/) for continuous terrain and [Voronoi regions](https://www.redblobgames.com/x/2022-voronoi-maps-tutorial/) for adjacency, watersheds or territories. Compare with authored layouts when encounter pacing matters.

Version the generator, seed, parameters and independent random streams. Sample elevation and moisture separately, classify biomes, then place roads, resources, objectives and spawn points under gameplay constraints. Use world coordinates across chunk boundaries. Resolve drainage sinks and disconnected islands deliberately.

Follow the [four-seed approval workflow](../levels/generation.md). Export layer grids for representative and failing seeds. Check seams, playable area, start safety, resource distances and objective reachability after decoration. Bound retries and test fallback. Reproduce a failure from the saved version before tuning.
