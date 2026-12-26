# One editable authority

Record editor, version, owning files, coordinate system, import command and output paths. Prefer TMJ and TSJ for machine-edited Tiled sources when the importer supports them. Keep existing TMX and TSX workflows intact. Track project definitions, templates, rule maps, world files, relative asset references and pinned scripts. Keep personal editor sessions out of source control.

Separate editable source, generated outputs and local proof. Never hand-edit generated engine scenes. Keep gameplay overrides in engine wrappers keyed by stable IDs. For engine-native projects treat scenes as authoritative and export the same neutral review data. Maps is read-only.

Before AI edits, inspect the current source and dependencies. Preserve unknown properties and manual layers. Stage a small change, compare the object and tile diff, reopen it in the chosen editor and reimport twice. Confirm a manual change survives a full rebuild. Ask before any destructive conversion.
