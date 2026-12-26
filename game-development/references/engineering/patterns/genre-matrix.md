# Genre starting points

Pick the observed problem across active genres once. These are project heuristics. A game with no recurring structural issue can keep plain functions and records. Open selected entries from the [catalog](index.md).

| Gameplay pressure | First candidates | Discriminating test |
| --- | --- | --- |
| Action RPG, fighting or platforming | State, Component | Interrupt a hit during landing or stun |
| Turn RPG, tactics, cards or puzzles | Command, State | Undo, reject duplicate input and replay |
| Collection RPG or equipment-heavy game | Type Object, Flyweight | Upgrade one instance without changing its siblings |
| MMORPG or persistent social world | Component, Event Queue | Reconnect without duplicating durable rewards |
| Competitive shooter, extraction or MOBA | Command, Game Loop | Replay reordered and repeated commands against authority |
| Co-op, survival, party or horror | Observer, Event Queue | Remove a player while alarms and revives are pending |
| Open world or sandbox crafting | Spatial Partition, Dirty Flag | Cross chunk boundaries while construction changes paths |
| Roguelike or roguelite | Type Object, Prototype | Recreate a seeded run after failure without shared mutable gear |
| Bullet hell or swarm combat | Object Pool, Data Locality | Measure a full-capacity burst and verify exact hit count |
| Incremental, idle or casual | Dirty Flag, Game Loop | Compare batched progress after suspend with active simulation |
| Management and economic simulation | Update Method, Double Buffer | Reverse updates without creating or losing stock |
| Strategy simulation | Command, Spatial Partition | Compare target selection with a reference query |
| Racing, sports or rhythm | Game Loop, Command | Replay timed inputs at different refresh rates |
| Board games and chance-based games | Command, Double Buffer | Verify simultaneous choices and reproducible outcomes |

For networked games also check [authority](../../multiplayer/architecture.md). For important algorithms, use [actual input/output comparisons](../../algorithms/index.md). Neither table establishes fairness or performance.
