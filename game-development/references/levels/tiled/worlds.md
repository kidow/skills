# Regions and connections

Use [Tiled Worlds](https://doc.mapeditor.org/en/stable/manual/worlds/) for global placement. Track origins, map scales, floors, negative chunk coordinates and boundaries. A world file describes layout. Implement streaming, persistence and cleanup in the game. Preserve stable identifiers for saved transitions.

Register regions separately and represent stairs and portals as directed links. Verify return paths only where intended. Check destination clearance before transferring control. Test both directions, interrupted transitions, reload after crossing, camera continuity, duplicate actors and unloading. Maps draws schematic links from exported portals. Use the object list for exact directions and arrivals.
