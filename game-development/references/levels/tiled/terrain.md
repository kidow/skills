# Terrain editing

Use the [Terrain Brush](https://doc.mapeditor.org/en/stable/manual/terrain/) for local boundary joins. Decide whether transitions connect through corners, edges or both. Cover isolated islands, bends, crossings, one-cell gaps, holes and map edges. Avoid transforms that invert authored lighting.

Compare a painted fixture against all valid neighbor combinations. Ensure grass, water and cliffs preserve their logical cost, walkability and height. Edit one boundary and confirm no unrelated areas change. Escalate repeated multi-layer patterns to [Automapping](automapping.md).
