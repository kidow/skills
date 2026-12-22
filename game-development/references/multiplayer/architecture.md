# Decide where the game runs

Select the smallest arrangement that can test the [multiplayer promise](index.md). Write three separate decisions. Identify who settles each disputed action, how messages travel and how replicas converge. The lobby owner, simulation host and owner of a save can be different participants.

## Choose the authority

| Situation | Candidate to test | Cost or failure to expose |
| --- | --- | --- |
| Couch play | One simulation with per-seat input, profile and camera | Screen peeking, controller reassignment and pause scope |
| Friends playing a short mission | Listen server, with one player running the authority | Host advantage, host load and mission recovery on departure |
| Ranked play or valuable rewards | Trusted dedicated simulation or a service able to independently verify the result | Capacity, region latency and deployment overhead |
| Asynchronous turns | Versioned action log and one arbiter per game | Two writers submit the same turn before receiving the acknowledgement |

Study [Epic's network modes](https://dev.epicgames.com/documentation/en-us/unreal-engine/networking-overview-for-unreal-engine) for how running a local player on the server changes the tradeoff. A peer connection can still use a single authoritative host. Relaying traffic leaves the gameplay trust decision open.

## Build one vertical interaction

1. Separate seat identity from device and connection. One machine may host multiple local players. Keep their actions attributed individually when joining a remote game.
2. Define the input, legal starting state, accepting authority, public result, private feedback and persistence boundary. Example — two players lift a crate simultaneously. The simulation accepts one claim against its current revision. Both see the same carrier, the rejected player regains control and the team inventory changes once.
3. Test offline with two seats or independently controlled clients. Swap the host and repeat. Remove the owner mid-action and verify the declared fallback. Measure whether hosting changes outcomes before choosing [infrastructure](infrastructure.md).

For a networked game pair [transport](networking.md) with [state synchronization](replication.md). Keep local-only projects free of connection, relay and hosting requirements.
