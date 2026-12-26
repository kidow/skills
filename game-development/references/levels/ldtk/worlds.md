# Rooms, worlds and streaming

Pick a [world layout](https://ldtk.io/docs/general/world/) that matches traversal. Linear suits ordered stages. Free suits irregular placements. GridVania aligns rooms to a shared world grid. A neighbor in the editor is not proof of a traversable door.

Give each playable level a stable map ID and its [level IID](https://ldtk.io/docs/game-dev/json-overview/unique-identifiers/). For every portal record source, destination, arrival marker, entry condition, facing and return rule. Verify one-way exits deliberately. Move a room and test world-to-local conversion, camera limits, spawn clearance and persistence in both directions. Inspect the Maps connection diagram as a schematic.

With [separate levels](https://ldtk.io/docs/game-dev/json-overview/optional-separate-levels/), version the .ldtk and referenced .ldtkl files together. Resolve externalRelPath relative to the project file. Test missing files, case-sensitive paths, stream unload/reload and a clean package. Recheck linked portals when changing arrival positions.

For assembled rooms, validate each authored room and the [generator](../tiled/procedural-generation.md) separately. Confirm socket compatibility, key-before-lock order, reachability and safe spawn on four distinct reproducible seeds. Link game-critical assembly or pathfinding to Algorithms.
