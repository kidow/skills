# Apply, cancel and restore

Give every option one stable key, typed range or allowed set, default source, owner, storage scope and schema version. Decide whether each value belongs to the installation, device, profile or save. Follow the selected [storage strategy](../engineering/saves.md). Avoid syncing unsupported device modes.

Keep committed, edited and effective values distinct. Immediate preferences persist on success. For a preview, apply to runtime only, restore the snapshot on cancel and commit after confirmation. Mark restart-only changes as pending. Warn about dirty edits before leaving. Reset a category without touching unrelated keys or progress.

Validate before applying and verify the actual runtime value. On write failure show the unsaved state and offer retry or revert. Use [display recovery](display.md) for unsafe modes. On migration transfer renamed keys, bound invalid values and preserve valid unrelated choices.

Test change → cancel, change → apply → relaunch, reset → cancel, interrupted write, corrupted record, stale cloud profile and switching devices. Check the game behavior as well as the displayed control.
