# Save and upgrade failures

Follow the approved [save strategy](../engineering/saves.md). Use disposable profiles, sanitized old-version fixtures and a known valid backup. Record expected progress, currency, settings, unlocks and pending transactions before each fault. Never corrupt a player's only copy.

Simulate failure before writing, during staging, after commit and before acknowledgment. Inject storage denial, quota exhaustion, truncated data, stale schema and an incompatible future version. Exercise force quit and reopen in the actual host where safe. Use a controlled clock for time jumps.

For cloud or hybrid saves exercise two offline writers, retry after lost acknowledgment and switching profiles during sync. Verify the intended winner or explicit conflict UI. Reopen twice. Check no duplicate rewards, no silent reset, preserved unrelated settings and recovery from the last valid snapshot.
