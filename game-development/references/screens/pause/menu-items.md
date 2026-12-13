# Select and order actions

Build the list from the active mode, scene, authority, storage and available input. Record action, availability, effect, return destination and verification case in the [screen inventory](../index.md). Hide irrelevant features. For temporary restrictions explain why the action is unavailable and how to restore it.

## Order by intent

1. Focus Resume or Back to match when opening the root. Preserve the caller's focus after a child closes. Never focus an irreversible action by default.
2. Include frequent contextual actions such as retry, objective, hint or build summary. Distinguish restarting a checkpoint from abandoning an entire run. Preserve the current attempt if the player cancels.
3. Include [save and load](../save-load.md) only where supported. Show the latest successful save and distinguish pending writes, failure and unavailable storage. An autosave-only game can show checkpoint information without a manual save command.
4. Link [settings](../../settings/index.md), help, controls and accessibility as needed. Reuse the same underlying preferences as the title screen. Explain options unavailable during play.
5. Separate return to hub, title, leave match and quit application. Offer only destinations the platform supports. Name the destination explicitly.

## Protect progress

Compute the actual loss, affected slot, pending rewards and penalties before committing. Use a [confirmation](../dialogs.md) for meaningful loss, with the safe choice focused. For a verified lossless quick retry avoid repeated prompts. If consequences change while a dialog is open, refresh or invalidate it.

When saving on exit is promised, wait for confirmed success before leaving. On failure retain the session and offer retry or cancel. Allow an explicit leave-without-saving choice only under the game's established rules. Prevent duplicate submissions while waiting.
