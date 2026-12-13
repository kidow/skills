# Verify the in-game menu

Use [targeted setup](../../testing/targeted.md) immediately before the affected state. Drive the actual menu with player controls. Exercise the short route after each change and all applicable cases at milestones. Use disposable profiles for destructive and interrupted-save cases.

## Short route

Observe a live counter or moving object. Open the menu, check the mode label, focus, audio and clock. Enter settings, change a reversible option, cancel and return one level. Resume. Verify one restoration of gameplay input, the correct counter value and no leaked confirmation. Repeat with the affected action and a neighboring path.

## Additional cases

- Open during movement, a transition and slow motion. Hold Escape or confirm through the animation. Expect one transition per press and no unintended action after return.
- With a dialog open, disconnect the active device, change focus and reconnect. Verify the remaining pause reasons and a reachable recovery action. Repeat with controller-only and touch input where supported.
- Try remapped buttons, browser capture loss and platform back. Check prompts and that the game does not navigate away unexpectedly.
- Test busy backgrounds, long strings, maximum text scale, safe areas and reduced motion against [approved frames](../../testing/visual-regression.md). Verify sound and timing in motion.
- Attempt restart and exit with unsaved progress. Cancel, retry after a simulated write failure and relaunch after a confirmed save. Verify the exact checkpoint, balance and retained settings.
- In live play, keep another client active while the menu is open. End the match during a leave prompt. Expect one result, no stale resume and no duplicated reward. Test approved shared pauses separately.
- Repeat open and close cycles. Compare listener counts, time scale, cursor capture and audio levels. Confirm no cumulative attenuation or duplicate callbacks.

Use the [existing evidence rules](../../testing/strategy.md). Record mode, build, input, expected and observed clock behavior, focus and return target. Keep missing device checks open. Preserve comparison evidence for failures and milestones.
