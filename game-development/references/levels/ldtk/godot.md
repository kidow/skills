# Godot import trial

Compare the project's native editor with an LDtk importer only when [selection](../editor-selection.md) calls for it. One option is the community [Godot LDtk Importer](https://github.com/heygleeson/godot-ldtk-importer). Verify its release against the exact Godot and LDtk versions. Review source, license and editor execution in an isolated project before enabling. Obtain approval for a dependency that changes core architecture or saves.

1. Import one room with a shifted collision grid, mirrored tile, start, door and target. Inspect generated nodes and TileSets. Confirm which layer classes the installed version emits.
2. Keep authored scripts, collision policy and gameplay scenes outside regenerated files. Bind entity types to packed scenes with a repeatable post-import step. Resolve links after instantiation. Test reimport after moving a door and repainting a corner.
3. Read the imported grid and tile data back from engine resources. Normalize Godot atlas coordinates, alternatives and flip flags to LDtk IDs. Capture runtime transforms, collision and actual trigger behavior independently. Report missing mappings explicitly.
4. Reopen a clean checkout, run the exported build and compare a portal round trip. Confirm scripts, textures, external levels and case-sensitive paths survived packaging. Record manual repairs and repeated edit time before committing to the workflow.
