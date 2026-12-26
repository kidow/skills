# Gameplay objects

Use [typed custom properties](https://doc.mapeditor.org/en/stable/manual/custom-properties/) and stable string IDs scoped to the map. Define required fields, units, default values and migration behavior. Keep save IDs stable across editor reordering. Convert engine coordinates and anchoring before drawing markers.

| Kind | Contract to check |
| --- | --- |
| spawn or enemy | actor, facing, footprint, team and safe clearance |
| npc or event | dialogue, quest or encounter ID, prerequisites and replay behavior |
| portal | destination map, arrival ID, direction and unlock condition |
| camera | limits, priority and transition |
| audio or light | cue or material, falloff, priority and blending |
| checkpoint | respawn facing, restore constraints and recovery path |

Resolve game IDs against the actual content catalog. Export expected object IDs and independently collect those loaded by the engine. Include required gameplay objects only. Reject duplicate IDs, dangling catalog references and missing objects.
