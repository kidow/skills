# Godot multiplayer

Choose the [session model](../index.md) and match APIs to the installed Godot major version. The following path assumes Godot 4.

## Host a room with one shared switch

1. Create an ENetMultiplayerPeer for local desktop testing and assign the successfully created server or client peer to the scene's MultiplayerAPI. Observe connection, failure and disconnect signals. Keep the test local. Select a browser-compatible transport separately for [web exports](../platforms/web.md). See [Godot high-level multiplayer](https://docs.godotengine.org/en/stable/tutorials/networking/high_level_multiplayer.html).
2. Give the room controller the same NodePath across peers. Use stable names for dynamically spawned nodes and match RPC declarations. Bind each connection to its player at admission. Treat peer IDs as connection-scoped when handling reconnect.
3. Use [MultiplayerSpawner](https://docs.godotengine.org/en/stable/classes/class_multiplayerspawner.html) for authority-created player scenes under a shared spawn root. Ensure each client sends input only for its own player. Handle host input once through the same validation path.
4. Let the authority validate switch reach and update the gate. Use [MultiplayerSynchronizer](https://docs.godotengine.org/en/stable/classes/class_multiplayersynchronizer.html) for selected state. Send stable IDs for inventory or materials, then resolve local resources. Restrict private hints per peer.

## Acceptance

Start two independent instances with distinct profiles. Activate the switch before the second peer enters, then test simultaneous use, a disconnect during a scene change and a second join. Expect identical gate state, exactly one avatar per active player and one transition per accepted action. Check spawn paths and replication visibility if a late observer sees an empty room. Repeat with [exported clients](../../engines/godot.md) on target devices.
