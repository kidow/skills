# From invitation to a playable seat

Follow the [multiplayer route](index.md) for the agreed group size and platform. Prototype a private room before adding search, ranked queues or party management. For shared-device games use [local seats](modes/local-multiplayer.md).

## Trace the join

1. Start with a signed-in profile or an agreed guest identity. Name the party leader, lobby owner, simulation authority and seat owner independently. Handing off lobby administration alone cannot restore the game.
2. Offer only supported routes such as host, direct invitation, join code, rejoin or browse. Show privacy, region, compatible version, occupied and reserved seats, mode, start rule and whether joining mid-round is allowed. Keep invite secrets and private game state out of public metadata.
3. Check build, content, account restrictions, blocked players, cross-play preferences, capacity and role availability again when admitting the player. An old search result is advisory. Reserve a seat once, expire abandoned reservations and resolve simultaneous final-seat requests at one authority.
4. Show joining, connecting to the match, loading, ready and failed separately. Bind callbacks to an attempt ID so a late invite cannot undo cancellation. Allow cancellation during each wait and explain how to recover from an expired code, incompatible content, denied invite, full room or failed connection.
5. Agree when roster or map changes invalidate readiness. Freeze the roster against a revision before loading. Keep late arrivals in an explicit queue or observer state. Clear stale readiness between rounds.

[Steamworks lobbies](https://partner.steamgames.com/doc/features/multiplayer/matchmaking) illustrate discovery and invitations. Design the subsequent [game session](sessions.md) independently. Verify a cold-launch invite, invite during another match, two contenders for one seat, a leader leaving during load and a second round with the same party. Record the seat count and what the rejected player saw.
