# Mobile multiplayer

Pair [mobile device checks](../../platforms/mobile.md) with the [shared session plan](../index.md). Specify an inactivity grace period, how peers see an interruption and what happens after the seat expires. Test a player-hosted game's suspension policy early.

## Recover one interrupted match

1. Give each join an identity, session generation and last confirmed revision. Persist the minimum authorized resume state as play progresses. Keep secrets out of shared logs. A timeout must resolve an abandoned player even when the client sends no final message.
2. On background entry, clear touch and voice transmission state. Use the engine's lifecycle bridge and verify it against [iOS scene transitions](https://developer.apple.com/documentation/uikit/uiscenedelegate/scenedidenterbackground%28_%3A%29) or [Android process behavior](https://developer.android.com/guide/components/activities/process-lifecycle). Android can terminate a process without invoking onDestroy.
3. Treat route changes as prompts to inspect transport health. On Android, [default network callbacks](https://developer.android.com/develop/connectivity/network-ops/reading-network-state) can report a lost default route during handover. Test the actual session before declaring a disconnect. Limit retries, avoid parallel reconnects and offer a clear cancel path.
4. On return, validate the session generation, recover a fresh snapshot and reapply only pending eligible actions. Restore controls and voice according to current permission and mute settings. If the match ended, show the recorded result once.

## Acceptance

On actual supported devices interrupt a pickup, switch Wi-Fi to cellular where authorized, lock the device and return before and after expiry. Repeat after process termination. Verify seat reuse, one inventory change, no stuck movement, no unexpected microphone activation and a clear experience for remaining players. Record bytes transferred, reconnect time, frame pacing and thermal behavior during sustained play.
