# Reusable map elements

Use [Tiled templates](https://doc.mapeditor.org/en/stable/manual/using-templates/) for repeated doors, NPCs, enemies and loot. Keep defaults such as interaction shape and behavior class in the template. Give each instance its own ID, state key and destination. Avoid copying template IDs into saves.

Test inherited defaults and deliberate overrides, then change a default and verify both instances. Confirm the importer supports template references or expand them in a disposable export. Include templates in change tracking. Document reusable units in the component showcase where applicable.
