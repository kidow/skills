# LDtk review checklist

Use the existing per-map check and its evidence. Avoid duplicating checks for every cell or asset.

- [ ] On new projects and tool changes, record the [representative trial](../editor-selection.md). Preserve existing reviews for unrelated rooms.
- [ ] Match the selected level, external files, schema, layer offsets, defined cell values and tileset indices. Compare each imported grid, tile placement, flip and generated tile order against the source.
- [ ] Match entity IIDs, types, anchors and typed field values. Validate reference destinations and exercise doors, checkpoints, blocked starts and required routes in both directions when appropriate.
- [ ] In Maps, toggle IntGrid and Auto paint. Check visible seams, collision, decoration and safe landing at game scale. In Asset Library inspect the sheets, layer usage, license and credits. Link only critical algorithms, such as pathfinding or generation, to actual input/output captures in Algorithms.
- [ ] Play the imported build. Check camera and audio zones, transition time and performance. Verify a changed corner or moved entity after reimport. For generated content include the required seed replays.
- [ ] Resolve red rows before review. Inspect the actual evidence and save the resulting review fingerprint. Recheck after refresh. Changes to a selected level, its used definitions, sheets, dependencies, destination markers or build reopen affected checks. Do not reset unrelated rooms.

The reader detects structural discrepancies, not whether art is attractive, whether collision shapes feel fair, or whether an importer genuinely ran. Keep source previews, runtime evidence and human approvals distinct. If an engine or device is unavailable, record what was checked offline, keep actual play unverified and continue independent work.
