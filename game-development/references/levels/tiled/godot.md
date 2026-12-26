# Godot map spike

Compare the built-in TileMapLayer workflow, [Tiled scene export](https://doc.mapeditor.org/en/stable/manual/export-tscn/), [YATI](https://github.com/Kiamo2/YATI) and a small JSON adapter when relevant. Use the same sample and reject unsupported paths early. Follow [Godot import review](../../engines/godot-imports.md) before using plugins. Test in isolation and pin compatible versions.

The [Tiled 1.12.2 exporter](https://github.com/mapeditor/tiled/blob/v1.12.2/src/plugins/tscn/tscnplugin.cpp) emits TileMap. Check the target version against [Godot's deprecation guidance](https://docs.godotengine.org/en/stable/classes/class_tilemap.html). Verify layer extraction can be repeated without losing overrides. Official scene export needs resPath on objects. Test omitted paths, image layers, image collections, shared tilesets, hex transforms and animation frame order against current exporter limits.

Keep imported data below a gameplay wrapper. Compare scene tree, navigation, collision masks, sorting and custom signals. Test reimport, launch, transition, packaged export and a clean checkout before adopting a route.
