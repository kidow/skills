# Minimap, world map and navigation

Choose a map only if it helps a specific decision. Compare a landmark, compass, edge indicator, local minimap and full map. Record whether opening it pauses simulation. Preserve deliberate uncertainty and respect discovery rules.

1. Define world origin, axes, scale, rotation convention, floor, camera direction and valid bounds. Use one transform for world markers and its inverse for pointer placement. Distinguish north-up and player-up. Test cardinal directions, round trips and map corners.
2. Classify markers by urgency, discovery, vertical separation, ownership and destination. Pair symbols with a legend. Cluster at low zoom while retaining the selected objective. Indicate above, below or unreachable when known. Never imply a straight-line route through a blocked path.
3. Decide what remains unknown. Render explored, currently observable and remembered areas separately. Remove stale dynamic markers. Avoid spoilers in tooltips, labels, search and screen-reader descriptions.
4. Support pan, zoom, recenter, filter, select and remove waypoint with each supported input. Preserve the prior view on return from [quest details](quests.md). Offer an accessible objective list when map reading is difficult.

Test overlapping markers, rotated maps, disconnected floors, procedural seeds, fast travel, reload and shared pings. Confirm a marker does not outlive its entity. Compare [Monster Hunter Rise's icon and detailed map descriptions](https://game.capcom.com/manual/MHRISE/en/switch/page/4/1) with [God of War Ragnarök navigation assistance](https://www.playstation.com/en-us/games/god-of-war-ragnarok/accessibility/).
