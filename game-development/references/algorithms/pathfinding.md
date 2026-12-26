# Routes and reachability

Read [Introduction to A*](https://www.redblobgames.com/pathfinding/a-star/introduction.html) and [implementation notes](https://www.redblobgames.com/pathfinding/a-star/implementation.html). Define nodes, directed edges, traversal costs, clearance and legal corner cuts from the actual collision model. Include keys, traversal mode or time in state when they change legal moves.

Use BFS for uniform steps, Dijkstra for varying nonnegative costs or a movement budget, and A* for a goal with a safe lower bound. Scale distance by minimum step cost. Portals can break that bound. Compare optimal cost with Dijkstra on small fixtures. Treat equal-cost routes as valid unless tie order matters for replay.

Record endpoints, blocked cells, path, cost, expanded nodes and latency. Test same cell, sealed goal, narrow passages, moving target and door changes during pursuit. Discard stale requests and cap replanning. Verify actual traversal, stopping distance and fallback in play. For shared goals see [flow fields](flow-fields.md).
