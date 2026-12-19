# Content authoring and validation

For structured data connect the [actual game export](integration.md) to the dashboard. Validate dependencies after changes and compare the loaded result with the source before marking delivery.content verified.

Keep stable IDs, display text, tags, availability, version, asset references and owner for every definition. Use translation keys only when localization is in scope. Keep runtime instances separate. Author in the project's existing format, validate a small batch, import into a test scene and review the result before producing more.

| Family | Required decisions | Failure to reproduce |
|---|---|---|
| Items and equipment | Stack limit, rarity, modifiers, slot, durability, binding | Swap with full inventory or remove equipped item |
| Inventory and crafting | Capacity, sort stability, ingredient alternatives, output reservation, salvage | Cancel after consuming materials or recycle for unbounded gain |
| Shops and rewards | Stock refresh, currency, weighted pools, guarantee, duplicate policy | Double claim, zero eligible rewards or interrupted purchase |
| Skills and status | Activation cost, cooldown clock, targeting, stacking, refresh, removal order | Simultaneous expiry, pause and respec while active |
| Progression | Experience thresholds, branching prerequisites, class changes, refunds | Circular prerequisite or skipped level |
| Achievements and collections | Discovery versus ownership, trigger, retroactive credit, unique reward | Reconnect or import old progress twice |
| Events | Time zone, eligibility, expiry, grace period, fallback | Claim across a season boundary |
| Tutorials and endings | Required facts, optional skips, final outcome, post-game access | Skip a lesson, reach multiple ending conditions |

Example batch: define ore, tile and a recipe consuming two ore per tile. Check zero, one and two ore, full inventory, canceled craft and save after completion. Reconcile total ore and tiles after retries.

Check unique IDs, valid references, range and unit consistency, reachable prerequisites and missing assets. Check translation coverage for multilingual projects. Reject or explicitly handle cycles. Maintain an ID migration table for retired content. Route quest transitions to [quests](../narrative/quests.md) and level sequences to [encounters](../levels/encounters.md).
