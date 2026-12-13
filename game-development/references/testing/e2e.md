# Play through the running game

Launch the actual game in an isolated profile. Record the build, environment and entry path. Use the player's supported input, observe the rendered response and check the resulting state. A debug command that skips the interaction proves only the remaining path.

For a short check, reach the change, perform the action, observe feedback, then cancel, retry or return. Example: change music volume, hear the preview, cancel and confirm the original mix returns in play. A screenshot of the slider cannot verify audio.

For a milestone, trace first launch → setup → core action → success or failure → result → retry or exit. Repeat as a returning player where supported. Exercise all required branches in the [screen inventory](../screens/index.md), including interruptions, back behavior, [settings](../settings/index.md) and an ending when in scope. Traverse the uninterrupted critical path as well as isolated branch fixtures.

Record where the path stopped, last successful action and expected next signal. Distinguish editor, browser, emulator and installed build. Use the exported package for [release](release.md).
