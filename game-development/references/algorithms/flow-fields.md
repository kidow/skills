# Shared destinations

Use [Flow Field Pathfinding](https://www.redblobgames.com/pathfinding/tower-defense/) when many actors share a goal. Compare one reverse search plus lookups against individual engine requests at expected peak population.

Start at the goal and traverse incoming edges with their original forward costs. Use BFS for equal steps and Dijkstra otherwise. Each actor selects a legal neighbor minimizing step cost plus remaining cost. Break ties consistently and avoid zero-cost cycles. Mark unreachable areas explicitly. Separate fields by clearance, movement class and goal.

Export direction arrows and costs before and after a tower or bridge changes the graph. Invalidate affected fields on topology changes. Reject placement that seals required spawns. Test crowd jams separately from route correctness. Measure rebuild spikes, memory and stuck agents.
