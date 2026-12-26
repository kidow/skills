# Map production and Tiled

Use this workflow whenever layout, movement or spatial decisions matter, including 3D and engine-authored games. For decks or abstract games without relevant spaces, record the reason in [Maps](../../../scripts/usage.md#maps). Never require a Tiled installation for unrelated games.

For a new 2D tile game start with [Tiled](https://www.mapeditor.org/). Compare the same representative layout in Tiled, the engine editor and [LDtk](https://ldtk.io/). Use a doorway, slope or inner corner, animated tile, obstructed spawn, portal and one custom event. Measure iteration time, visual fidelity, importer losses, automation and maintainability. Rule out incompatible options with evidence. Choose one [authoring source](project-structure.md). Preserve existing projects unless migration has a clear benefit and approval.

1. Follow [individual layout approval](../index.md) or [generated layout approval](procedural-generation.md) before production. Compare traversal constraints before decoration.
2. Define [tilesets](tilesets.md), [layers](layers.md), [terrain transitions](terrain.md) and [Automapping](automapping.md).
3. Define [objects](objects.md), [templates](templates.md) and [world connections](worlds.md).
4. Choose [engine integration](engine-integration.md), [Godot](godot.md) and [automation](automation.md). Run [validation](validation.md) after each affected change.

Use the [official manual](https://doc.mapeditor.org/en/stable/) and verify tools against the pinned version. Tiled [permits commercial game creation](https://discourse.mapeditor.org/t/tiled-licence-question/453). Review editor redistribution separately. Check all tiles, scripts, plugins and dependencies under [distribution rules](../../assets/distribution.md).
