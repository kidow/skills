# Unreal Engine multiplayer

Pair the [multiplayer plan](../index.md) with [Unreal packaging](../../engines/unreal.md). Inspect the project's replication system, movement code, online subsystem and target server type. Retain existing conventions for Blueprint or C++.

## One door, two clients

1. In [Play In Editor](https://dev.epicgames.com/documentation/en-us/unreal-engine/play-in-editor-multiplayer-options-in-unreal-engine), choose two players. Start with Play as Listen Server for a player-hosted game. Run Play as Client to exercise the dedicated server world without a local server player.
2. Put the request on the player's own controller or possessed pawn. Pass the target door and intended action. A client call to a server RPC on an unowned world object can be dropped. Check the [RPC execution matrix](https://dev.epicgames.com/documentation/unreal-engine/remote-procedure-calls-in-unreal-engine).
3. Resolve access, distance and contested actions on the server. Replicate the resulting open state on the door. Route both authority changes and replication notifications through an idempotent visual update. Avoid depending on a multicast event to reconstruct the state for a later arrival.
4. Keep private clues restricted to intended recipients. Test visibility through spectators, possession changes and travel. Ensure server-only rules do not require a camera, audio device or HUD.

## Acceptance

Use [Network Emulation](https://dev.epicgames.com/documentation/en-us/unreal-engine/using-network-emulation-in-unreal-engine) on isolated test peers to delay one request and lose a later update. Record the configured direction and measured round trip. Check both views after recovery, then join while the door is already open. Repeat on separate processes with packaged maps. A door that works only for the listen host suggests an ownership or local presentation error.
