# Steam

Prefer existing Steamworks identity, lobby, networking and inventory features before extra hosting. Keep [publisher keys](https://partner.steamgames.com/doc/webapi_overview/auth) off clients. [Steam Datagram Relay](https://partner.steamgames.com/doc/features/multiplayer/steamdatagramrelay) protects relayed traffic but cannot adjudicate a dishonest host. Verify the actual connection route and host departure.

For friendly competition document the limits of client submissions. [Trusted leaderboard writes](https://partner.steamgames.com/doc/features/leaderboards) require the Web API. Validate score provenance on trusted infrastructure before posting. Compare [VAC and game bans](https://partner.steamgames.com/doc/features/anticheat) only where relevant. Test offline mode, entitlement and identity transitions.
