# Repeatable export

Check the installed version and help before using [CLI export](https://doc.mapeditor.org/en/stable/manual/export/). For example, from a disposable build directory run tiled --export-map with the input map and a distinct output path. Use --export-tileset for a supported target. Confirm the output exists and is current. On Linux confirm whether a display is required. Review JavaScript extensions, project commands and external tool paths before execution.

Produce a separate TMJ audit copy with embedded tilesets and uncompressed numeric arrays. Preserve original files. Export matching layer images in the editor or engine. Have the game test harness write [the neutral map report](../../../scripts/usage.md#maps) using actual imported nodes, probes and play results. Do not derive observed results from the source manifest.

Regenerate affected outputs, compare content and refresh the existing dashboard. Keep the process local and reproducible before wiring existing CI. Dashboard refresh reads files only and never launches the editor.
