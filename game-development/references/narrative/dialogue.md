# Dialogue, branches and endings

Decide [voice coverage and casting](../audio/character-voices.md) before recording. Keep the dialogue node and line IDs stable across takes. Recheck delivery when the listener, branch or emotional intent changes.

When localizing, provide [branch-specific context](../localization/context.md) and [voice constraints](../localization/character-voice.md). Recheck changed relationships even when the line stays identical.

Give each speaker a goal, vocabulary, rhythm and forbidden knowledge. Write a neutral, trusting and suspicious response to the same event. Read aloud for voice. Label choices by discernible intent and preserve the promised meaning after localization.

Represent each node with ID, speaker, conditions, line key, player choices, effects and successor or terminal result. Keep conditions free of side effects. Apply consequences on confirmed choice. Use [ink's writing guide](https://github.com/inkle/ink/blob/master/Documentation/WritingWithInk.md) for an example of choices, knots and diverts.

Decide which branches rejoin and which outcomes persist. Carry a remembered consequence through a rejoin. For each ending list required flags, incompatible flags, priority at ties and a fallback. Test a player who missed all optional lore. Trace every terminal path to credits, replay or continued play. Check dead nodes, loops without exits, locked choices, repeated rewards and restored conversations.
