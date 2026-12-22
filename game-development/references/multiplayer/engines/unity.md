# Unity multiplayer

Choose the authority and target player count in the [multiplayer plan](../index.md). Inspect the installed editor, package manifest, lock file and existing networking code. Preserve a working stack. For an object-based project using Netcode for GameObjects (NGO), use this small client-server test.

## A contested pickup

1. Configure a NetworkManager, the project's transport and a registered player prefab with NetworkObject. Only the local owner drives input, camera and audio listener. Start a local host and a second player in [Multiplayer Play Mode](https://docs.unity.com/en-us/multiplayer/quickstarts/casual-co-op-quickstart). Give each instance separate local profile data.
2. Send a pickup request from each player's owned object. The server checks sender, distance, inventory capacity and current holder. Commit one holder and one inventory change. Use a stable game item ID for reconnects.
3. Replicate the current holder with a server-written NetworkVariable. Read its value on network spawn, subscribe to later changes and unsubscribe on despawn. Rebuild visible state from that value. Keep one-shot sounds separate so late joiners do not hear an old pickup. Check the [NGO variable guide](https://github.com/unity-technologies/com.unity.netcode.gameobjects/blob/develop-3.x.x/com.unity.netcode.gameobjects/Documentation~/basics/networkvariable.md) against the installed package version.
4. If using an existing Unity Multiplayer Services project, exercise [session creation and joining](https://docs.unity.com/en-us/mps-sdk/tutorials/build-your-first-session) separately. Keep the build compatible with the configured transport. Record the session owner and the simulation host separately. Ask before enabling a new hosted service.

## Acceptance

Race both requests, reconnect after acceptance and load a new scene twice. Confirm one item, no ghost prefab, one local camera per client and no duplicate callbacks. Repeat on [standalone builds](../../engines/unity.md) with a non-host winner. A successful editor run covers local logic only. Test the chosen production transport on separate machines before claiming online reachability.
