# Game algorithms

For a [shader](../shaders/index.md) meeting the scope test, set shader.algorithm to the matching system ID. Compare actual exported numerical results and GPU measurements here. Use Shader Lab for the associated visual comparison.

Register a system only if incorrect results could change a game rule, give players an unfair advantage or materially affect a performance target. Apply this test to engine features and custom code alike. For example, include targeting that decides who takes damage and crowd routing that threatens the frame budget. Skip routine menu sorting unless it affects gameplay. Genre suggestions below are optional.

State the impact in the existing rule field. If nothing qualifies, record a project-specific reason in excluded as described in [the registration guide](interactive-debugging.md#register-systems). Reassess when mechanics, player counts or performance targets change.

Use [Amit Patel's Red Blob Games](https://www.redblobgames.com/) to explore a design question. Pick only the applicable guides below. Start from actual mechanics, including hybrid games. Reuse one record for a shared system.

| Gameplay question | Starting points |
| --- | --- |
| Action RPG pursuit, co-op rescue or PvP spawn fairness | [Routes](pathfinding.md), [sight](visibility-and-line-of-sight.md), [map analysis](map-analysis.md) |
| Turn-based tactics, board games or strategy | [Coordinates](grids-and-coordinates.md), [routes](pathfinding.md) |
| Tower defense, RTS or management crowds | [Flow fields](flow-fields.md), [congestion](map-analysis.md) |
| Survival worlds or roguelike floors | [Terrain](procedural-terrain.md), [reachability](map-analysis.md) |
| Horror or stealth | [Visibility](visibility-and-line-of-sight.md), [pursuit](pathfinding.md) |
| RPG damage, loot, idle or incremental progression | [Distributions](probability-distributions.md) |

Define the player-visible invariant first. Compare engine facilities against a small custom approach using identical inputs and the approved target device budget. Prefer the engine when it passes. Document any custom requirement such as deterministic replay, unusual movement rules or measured scaling limits. Record the decision and [compare real captures](interactive-debugging.md). A tutorial visualization is a design aid only.

When importing code, verify the exact file and repository licence, version, dependencies and notices. Follow [distribution review](../assets/distribution.md). Accompanying examples may be MIT or Apache 2.0. Do not assume those grants cover article text, diagrams or unrelated repositories.
