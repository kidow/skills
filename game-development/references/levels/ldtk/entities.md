# Entities and interactions

Define [entities and typed fields](https://ldtk.io/docs/general/editor-components/entities/) before placing them. Limit starts by mode, bound patrol radii, specify nullable fields deliberately and constrain loot or dialogue keys to valid values. Use an EntityRef for a switch target and an array for ordered patrol points. Keep localized text in the game's string table.

Build an IID-to-node table first. Resolve references in a second pass after instances exist. For unloaded destinations, keep the level and entity IIDs and resolve them on arrival. Test a failed lookup, delayed load, duplicated room, deleted destination and save restored after a rename. Keep the engine save migration separate from an editor identifier change.

Record imported anchor coordinates in level pixels. Add total layer offsets to px once. When a renderer wants the top left, subtract pivot times entity dimensions from the anchor for rendering only. Report a point marker for pivoted objects when a rectangle would misrepresent the anchor. Verify actual trigger shapes in the game.

Check field types, ranges, enum membership, required item references and spawn counts in the importer. The dashboard checks declared fields, nullability, target links and observed field values. Only export non-sensitive gameplay fields to the local audit.
