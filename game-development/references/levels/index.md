# Selecting level work

Use [editor selection](editor-selection.md) for new projects and migrations. Follow the [LDtk](ldtk/index.md), [Tiled](tiled/index.md) or engine workflow that fits the game. Track playable regions in [Maps](../../scripts/usage.md#maps) regardless of engine or dimension. The dashboard never edits source layouts.

## Approve each hand-authored map and stage before implementation

For generated layouts use the [procedural approval process](generation.md). In a hybrid game, approve fixed layouts individually and apply the generator's approved rules to randomized sections. Test the connections between them.

Give each world map, region, interior, dungeon, tutorial, bonus area and individual stage a stable ID and plan revision. Present one plan at a time. Approval of a world map, neighboring stage or shared template does not cover individual layouts.

Show a readable overhead diagram, annotated route graph or board layout as appropriate. Mark the start, objectives, required and optional paths, locks, key events, hidden areas, checkpoints, failure recovery and exits where relevant. Explain the intended learning or difficulty change and any dependencies on other areas.

Ask for approval of this specific ID and revision. Wait before building its playable blockout, scene, gameplay logic or final art. Revise the plan on feedback and record the approved version in project records. Reopen approval if routes, objectives or other approved design decisions change. After implementation, compare the playable result with the approved plan and run [progression checks](validation.md).

Use [layout and blockout](layout.md) for maps, navigation, tilemaps and open-world composition. Use [encounters](encounters.md) for learning curves, dungeons, puzzles, secret areas and recovery. Use [generation](generation.md) for procedural content. Finish changed routes with [progression validation](validation.md).

Specify the intended player decision, entry state, exit state, required abilities, expected duration and allowed alternatives. Draw an annotated graph before detailing rooms. For non-spatial games use a graph of states, not a forced physical map. Pair changing objectives with [quest design](../narrative/quests.md).

Example: a ferry terminal teaches route reading. From the plaza players may visit the beacon or the keeper first. Both paths lead to the pier. The pier opens when the beacon is lit, including if the keeper was never met. Place an optional logbook off the main route. Test both orders, a missed logbook, a reload at the pier and a return after departure.
