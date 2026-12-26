# Choosing game AI

For pursuit, crowds and perception, select the [route, flow field or sight guide](../algorithms/index.md) and compare exported behavior in Algorithms.

Define what an actor can observe, remember and express before choosing a planner. Start with explicit states for a few mutually exclusive modes. Use a behavior tree for nested sequences that can return running, success or failure. Use utility selection when competing needs vary continuously. Normalize scores and require a meaningful margin or commitment time before switching.

Example: a courier waits for a parcel, walks a route, hands it over and returns. A closed gate triggers a bounded wait or alternate route. Cancel obsolete path requests when the destination changes. Record observed inputs, scores, chosen action and exit cause. Reproduce with the same clock and seed.

Use [graph search](https://www.redblobgames.com/pathfinding/a-star/introduction.html) on a grid or navigation mesh appropriate to agent radius. Use breadth-first search for uniform costs, Dijkstra for nonnegative variable costs and an admissible heuristic for optimal A* search. Replan on meaningful changes. Test unreachable destinations, moving obstacles, narrow passages and crowds. Budget searches per frame.

For procedural schedules enforce resting, work and travel constraints before adding variation. For adaptive difficulty choose an observable signal, bounded adjustment, cooldown and opt-out. Check that deliberate experimentation does not trigger an unwanted permanent change.
