# Mechanics and player decisions

Start with the [core loop](../systems/core-loop.md) and the active genre guides. Open only the rows that change what a player can choose or what the game must simulate. A puzzle game with authored rooms may need the world guide and a playtest alone.

| Decision or risk | Guide |
| --- | --- |
| Move, aim, strike, interrupt, combine abilities or apply status effects | [Combat and abilities](combat.md) |
| Own, collect, trade, upgrade, craft or lose items | [Inventory and rewards](inventory.md) |
| Gate objectives, route movement, schedule encounters or change world state | [World rules](world.md) |
| Make enemies, allies, crowds or automated opponents respond believably | [Game AI](ai.md) |
| Learn what was fun, confusing or worth another attempt | [Playtest observations](playtest.md) |
| Compare difficulty or changes to progression, economy and chance | [Balance Lab](balance-lab.md) |

## From a proposal to a playable rule

1. Name the decision and the competing options. Identify what the player can see before committing, the cost of delay and how success or failure becomes apparent.
2. Express one representative interaction with concrete units, ordering and boundaries. Give it a stable ID in the existing project data. Keep tuning values in the actual rules source. Record assumptions where the implementation diverges.
3. Implement the smallest playable case with normal input and feedback. Reproduce one good result, one alternate choice and one failure or recovery. For a deterministic rule, verify the edge just below, at and just above the threshold. For a probabilistic rule, include the unlucky tail.
4. Run a reproducible comparison when economy, progression or chance drives the loop. Bring the finding and an actual playable build to the existing direct play review. Capture fun, confusion and retry feedback together. A simulation cannot establish those answers.
5. After tuning, replay the exact changed case and one adjacent system it affects. Update the affected evidence and dashboard. Follow the project's [balance approval](../systems/balancing.md) and [regression](../testing/regression.md) rules.

Example decision record for a defensive move

| Field | Example |
| --- | --- |
| Player choice | Spend the last 20 stamina on a dodge or keep enough to counter |
| Rule | At tick 120 the dodge starts. Invulnerability covers ticks 123 through 128 inclusive. Cost is paid once on acceptance. |
| Boundaries | 19 stamina rejects the dodge. A strike on tick 122 connects, 123 misses, 129 connects. |
| Signal | Stamina changes at commitment, the trail marks protection, a dry click marks rejection. |
| Follow-up | Check buffered attack at recovery, save restrictions and whether the player understood the timing. |

Keep records close to their tests or data. Add a durable case only for a material rule, a regression or a shared fixture. Reuse the existing dashboard evidence for other changes.
