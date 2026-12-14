# Notifications and interruptions

Define event source, urgency, target player, expiry, deduplication key, presentation channel, recovery path and interaction policy. Keep one owner for delivery across game UI and platform overlays.

| Situation | Surface | Recovery |
|---|---|---|
| Immediate action required | Persistent contextual warning with alternate cue | Clear when resolved. Escalate only when necessary. |
| Decision blocks progress | [Dialog](../screens/dialogs.md) with explicit safe action | Preserve context and restore focus |
| Objective change | Brief banner and updated tracker | Reopen the journal |
| Repeated gains | Group by resource and time window | Retain accurate totals in inventory or results |
| Platform milestone | Coordinate with [achievement UI](../screens/achievements.md) | Retain unlocked state without a second celebration |

Reserve space for subtitles, active controls and essential feedback. Set priority, queue capacity and stale-event policy. Coalesce repeated events without dropping separate entitlements. Defer celebrations during instructions, dialogue and precise input. Separate message lifetime from reward processing. Respect reduced motion, mute, text speed and pause rules.

Stress example: complete a quest, earn three items, unlock a badge and lose connectivity together. Preserve the actionable connection state, update progress once and summarize earned items after recovery. Reconnect twice. Check no duplicate awards, no stale success notice, no focus theft and no reliance on a disappearing message.
