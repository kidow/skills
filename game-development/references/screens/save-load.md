# Continue, load and recovery

Use the selected [save strategy](../engineering/saves.md). Distinguish manual, automatic and checkpoint records. Show profile, progress, difficulty, last successful save and storage location where relevant. Separate pending writes from confirmed ones.

Define actions for empty, pending, valid, stale, incompatible, corrupt and conflicting records. Validate before leaving play. Preserve both sides of an unresolved sync conflict. Show the consequences of loading older data and offer cancel. Keep delete separate from load.

On failure retain a retry path and the last healthy copy. Test full storage, missing cloud access, two devices editing offline, an interrupted migration and a profile change. Verify the loaded checkpoint and inventory after relaunch.
