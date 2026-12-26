# Grids and coordinates

Use [hexagonal grids](https://www.redblobgames.com/grids/hexagons/) and [implementation notes](https://www.redblobgames.com/grids/hexagons/implementation.html). Specify orientation, origin, axis direction, scale and boundary tie rules. Keep one logical coordinate type. Convert offset rows or columns at storage and rendering boundaries.

For hexes use axial q,r and derive s = -q-r. Distance is the maximum absolute cube delta. Invert the camera before picking, round cube components and correct the largest rounding error to preserve the zero sum. For squares specify diagonal cost and corner permissions.

Exhaustively round-trip cell centers on a small board. Test negative coordinates, rotated or zoomed cameras, shared edges and map borders. Compare selected cells, reachable overlays and legal actions against actual turns. Record a screenshot and selected coordinates for disputed tiles.
