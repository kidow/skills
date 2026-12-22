# Shared session correctness

Use the [multiplayer test ladder](../multiplayer/testing.md) to separate routine automation, real group play, adverse connections and installed package tests. Record the latest results in the [offline report](../multiplayer/records.md).

Use isolated test clients and a controlled service. Define the authority for time, inventory, match results and reconnect state. Record client and server builds, session identifiers, simulated link conditions and the event order without credentials.

Exercise simultaneous actions, late joins, loss, latency, reordering, duplicate delivery, disconnection during settlement and rejoining after expiry. Include host migration only where supported. Verify what other players observe during pause, backgrounding and departure.

Compare each client's visible state with the authoritative result after synchronization. Confirm a single award per eligible player, no cross-profile state and a clear recovery path. Distinguish same-process simulation from independent clients on real connections.
