# A player guide from the shipping build

Always keep an internal Player Guide preview on the project dashboard, even for a small game. When no instructions exist, show the actual defaults or an empty state. Keep this private. A standalone manual is optional. Defer the decision to create and publish one until the owner chooses it. Never publish the dashboard itself.

Consider whether players need repeat access after onboarding. Compare in-game help with [Capcom's Monster Hunter Rise reference](https://game.capcom.com/manual/MHRISE/en/switch/page/3/3). A simple loop may need only contextual prompts. For complex combinations or recurring playtest confusion, propose a searchable explanation in the appropriate surface.

Use the [dashboard support record](../../scripts/usage.md#player-support) to preview instructions in context. Generate the controls portion from the game's binding source. Maintain only the surrounding explanations as guide entries. Avoid duplicate key labels in prose.

1. Identify edition, target and build. Show the shortest path to the first successful action, then explain pause, resume, save, quit and recovery as applicable. Give a visible outcome after each important step.
2. Group [controls](../input/visualization.md) by task and device. Explain press, hold, release, simultaneous inputs and remapping. Describe accessible alternatives and how to restore defaults.
3. Verify settings paths, local storage, cloud behavior and known limitations on the [tested target](../quality/pc-compatibility.md). Use redacted templates. Link relevant [support steps](../live-ops/troubleshooting.md).
4. Test from a clean profile and a remapped profile. Check translations with in-game context, controller glyphs, large text and printed page breaks. Have a first-time player follow the guide without coaching. Record what was actually tested.

Keep internal evidence, debug launch paths, account details and developer notes out of any public copy. Preview the approved locale and build again after each relevant change. Follow [publishing approval](index.md) before distribution.
