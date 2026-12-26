# IntGrid and movement

In one small room define a legend shared by authoring, import, physics and debugging. Keep zero empty. As an example, use 1 for solid, 2 for one-way, 3 for ladder and 4 for damage. Store collision mask, traversal cost and reaction per value in the game. Separate simultaneous meanings such as deep water and detection zones into different layers. Preserve IDs when renaming. Migrate data and saves deliberately before reusing a number.

Read [layer instances](https://ldtk.io/docs/game-dev/json-overview/layer-instances/) in row-major order. Cell (x, y) has index y × width + x. Add the layer's total pixel offsets exactly once after scaling by its grid size. Do not use the project's default cell size for every layer. Test a shifted layer, edge cells, a narrow passage, a blocked spawn and a non-solid hazard. Compare the imported cells with the IntGrid overlay in Maps.

For a top-down four-way walker, derive walkability with actor clearance. With jumping, moving platforms, keys or changing hazards, capture actual traversal with the relevant state. For critical movement logic link real cases to Algorithms, including one expected failure and the recovery path.
