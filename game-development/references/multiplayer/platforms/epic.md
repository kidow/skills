# Epic Online Services multiplayer

Use the [multiplayer plan](../index.md) to select services independently of engine choice. Confirm the project's SDK or engine plugin, product, sandbox, deployment and supported identity providers. Keep development and live contexts separate. Use existing authorized test identities. Keep external account setup and invitations subject to approval.

## Establish a party and one working interaction

1. Use the Connect flow for EOS Game Services and obtain the local Product User ID as described in the [lobby integration guide](https://dev.epicgames.com/docs/epic-online-services/multiplayer/lobbies-and-sessions/lobby-interface/lobbies-guide/lobbies-guide-intro?lang=en-US). Map it to a game participant independently of the display name. Handle cancelled login and identity changes.
2. Compare [Lobbies and Sessions](https://dev.epicgames.com/docs/epic-online-services/multiplayer/lobbies-and-sessions/lobbies-and-sessions-introduction?lang=en-US). Use a lobby for changing party membership and readiness. Evaluate sessions when advertising and joining a running match is the primary requirement. If using both, choose one owner for each roster transition.
3. Subscribe to [lobby events](https://dev.epicgames.com/docs/epic-online-services/multiplayer/lobbies-and-sessions/lobby-interface/lobbies-guide/get-notified-about-lobby-events), reconcile changes against the latest membership and remove subscriptions on teardown. Ignore stale callbacks from a previous lobby.
4. For [EOS P2P](https://dev.epicgames.com/docs/epic-online-services/multiplayer/nat-p2p-interface/p2p-guide/p2p-intro?lang=en-US), admit expected participants and agree on message types and authority. Alternatively connect to the selected server. Validate an actual shared pickup and reconnect after a roster change.

## Acceptance

Try an incompatible build, join cancellation, owner exit, connection loss and a second match. Check for duplicate event handlers and stale slots. If cross-play is planned, test the same flow across the actual target storefronts and devices. Record identity, lobby, transport, voice and gameplay outcomes separately. A lobby-only test leaves match replication unverified.
