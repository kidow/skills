# LDtk production

Start with [editor selection](../editor-selection.md). Use this branch when gameplay cells, typed objects or room connections drive editing. Preserve one canonical .ldtk project and its referenced files. Pin the editor, [JSON schema](https://ldtk.io/json/), importer and target engine. [LDtk permits commercial creations](https://ldtk.io/download/). Check each tileset, plugin and example separately under [distribution rules](../../assets/distribution.md).

1. Prove a playable route in [IntGrid](intgrid.md). Add [entities](entities.md) and test [room connections](worlds.md) before decoration.
2. Paint one [automatic layer](auto-layers.md) and compare the changed corner in the actual engine. Use [Godot](godot.md) only for a Godot target.
3. Connect [automation](automation.md) to the existing dashboard command. Use [validation](validation.md) for every affected map. Preserve [layout and generator approvals](../index.md) and the existing real play requirement.

Use the [official showcase](https://ldtk.io/showcase/) to find relevant games. For a game like Nuclear Blaze, ask whether a hazard remains readable while moving between rooms. Verify that hypothesis in your own build. A showcase entry alone does not establish a game's internal architecture.
