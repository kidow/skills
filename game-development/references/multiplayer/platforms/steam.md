# Steam multiplayer

Use an authorized development App ID, compatible builds and separate test accounts. Without those, simulate the [session flow](../index.md) locally and leave Steam invitations, overlay and transport unverified. Do not send real invitations without approval.

## Minimize recurring server costs

For Steam games, start by mapping every online need to Steamworks and game code. Prefer an existing platform feature when it covers the actual requirement. Show the least expensive viable setup first. For a private party, try a Steam lobby for discovery, one player as simulation host and [Steam networking with relay support](https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay?l=english). Measure host upload, CPU, disconnect recovery and fairness before adding infrastructure. A relay forwards traffic. The game still needs a simulation and state owner.

| Need | Evaluate first | Residual work |
| --- | --- | --- |
| Friends, invitations and public rooms | Steam lobbies and overlay | Admission, team rules, retries, readiness and match state |
| Session traffic | Steam Networking Sockets with Steam identities | Replication, corrections, validation and settlement |
| In-game speech | [Steam Voice](https://partner.steamgames.com/doc/features/voice) for capture and compression | Transport, recipient policy, decoding, spatial mix, playback and safety |
| Stats and competition | [Steam leaderboards](https://partner.steamgames.com/doc/features/leaderboards?language=english) and existing [ranking checks](../../systems/leaderboards.md) | Trusted writes need a protected Web API path and independently verified results |

When host trust, persistence, cross-store reach or availability fails a requirement, compare narrowing that requirement, adding a small trusted service, and hosting the full simulation. Record the unresolved gap, measured trigger, estimated monthly range, spending limit and fallback. Use [costs](../costs.md). Never promise zero total cost. Ask before external integration, server provisioning, paid commitments or changing the game promise. Keep credentials out of player builds and evidence.

## Speech without a separate voice host

When conversation drives a Steam co-op or party game, start with [Steam Voice](https://partner.steamgames.com/doc/features/voice) and Steam networking. [Steamworks features](https://partner.steamgames.com/doc/features?l=koreana) are available to Steamworks partners without a separate per-feature fee. Estimate the actual game topology, bandwidth, operations and any additional hosting separately.

1. Test contextual pings first so a player without a microphone can complete the shared decision. Keep equivalent channel and visibility limits. Respect permissions and the selected activation mode.
2. After activation use StartVoiceRecording and poll GetAvailableVoice and GetVoice for compressed audio. Stop capture on release or permission loss. Follow the installed SDK's stop and drain behavior. Never store raw voice in the normal test report.
3. Send short, sequenced packets to permitted recipients over the selected Steam transport. Keep voice traffic from delaying control or settlement messages. Apply the [channel matrix](../voice-chat.md) on team, radio, death and rejoin transitions. For confidential channels enforce membership before delivery.
4. Buffer briefly against jitter, discard stale speech, decompress with DecompressVoice and play through a per-speaker audio source at the matching sample rate. Use the game's mixer for positioning, obstruction, radio filtering, individual mute and gain.
5. Compare two players and the largest party with simultaneous talkers. Measure voice traffic separately from game state. Confirm intelligibility, bounded delay and silence for excluded listeners. Repeat without microphone access. If player-hosted routing cannot satisfy the goal, explain the precise gap before proposing an external service.

## Enter the same match from either launch path

1. Create a private test lobby with capacity, mode, region and protocol or build metadata. Keep unannounced roles and credentials out of searchable metadata. Use [Steam Matchmaking and Lobbies](https://partner.steamgames.com/doc/features/multiplayer/matchmaking) for discovery and readiness.
2. Route a running game's `GameLobbyJoinRequested_t` and a cold launch's `+connect_lobby` argument through one join operation. Wait for platform initialization, check membership and compatibility, and prevent duplicate joins. See [ISteamMatchmaking](https://partner.steamgames.com/doc/api/ISteamMatchmaking).
3. Have the designated authority confirm the roster and publish the approved game connection target. Use the project's transport, for example [ISteamNetworkingSockets](https://partner.steamgames.com/doc/features/multiplayer/networking). Track lobby entry, gameplay connection and successful state synchronization separately.
4. Define whether the lobby remains for rematches. On host departure, handle lobby ownership, world authority and settlement separately. Reconnect to a validated state or return to a safe lobby.

## Acceptance

Exercise cold and warm joins, a full lobby, stale invite, owner leaving during load, cancelled connection, overlay open during play and return after a round. Compare the visible roster with actual spawned players and verify one result per participant. If using relays, record the connection route and measured latency. Test the packaged Steam build between two independent devices before declaring platform support.
