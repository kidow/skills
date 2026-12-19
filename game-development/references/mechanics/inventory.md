# Inventory, equipment and rewards

Use when possession changes play. Start with one item moving through its full lifecycle. Expand only for real sources, sinks, owners and storage types. Keep pricing policy in the [economy](../systems/economy.md) and unlock pacing in [progression](../systems/progression.md).

## Ownership and transfers

| Decision | Example and test |
| --- | --- |
| Definition vs instance | A sword definition supplies its base damage. A particular sword keeps its rolls, durability and owner across equip, transfer and restore. |
| Stack identity | Only equal variants, bindings and expiry rules merge. With cap 10, adding 3 to 9 leaves 2 for another slot or an explicit remainder. |
| Capacity and overflow | Check slots, weight and reservations before pickup. Define partial acceptance, drop, mailbox or rejection. Protect required quest items. |
| Ownership | Distinguish player, stash, equipment, world and trade escrow. State who can use or remove an item and what happens at death or extraction. |
| Persistence | Migrate renamed or removed IDs and explain substitutions. Test an older save at full capacity and a disconnected owner. |

For pickup, trade or crafting, validate all inputs and the final inventory together. Apply the transfer once with a stable action ID. Write one result that can be read again after a retry. With networking, use the [authoritative game state](../systems/multiplayer.md). Reconcile an interrupted transfer without creating a second item or charging twice.

## Gear, recipes and upgrades

- Decide which slots conflict, how requirements are checked and in what order modifiers apply. Removing a strength item may invalidate a second equipped item. Resolve the chain deterministically and provide a safe destination for each item.
- Specify the recipe inputs, tools, fuel, queue time, output, by-products, cancellation and salvage. Test craft-one vs craft-many with shared ingredients, output occupying a freed slot and interruption on the completion tick.
- Check repeatable conversion cycles. If 2 ore make a bar, dismantling that bar into 3 ore creates 1 ore per cycle. Include discounts, refunds, bonuses and vendor resale in the same calculation. Identify intentional loops and their limiting cost.
- Define when upgrade rolls are made, what failure consumes and what the UI previews. Preserve paid results through reconnect and restore. Compare a lucky build with a plausible unlucky one at the next required objective.

## Reward tables

Choose guaranteed entries, independent rolls or a weighted pool with or without replacement. Distinguish a zero-weight entry from an empty reward. For weights 6, 3 and 1, a single uniform integer from 0 to 9 gives intervals 0–5, 6–8 and 9. Test the exact interval edges and the all-zero case. Define when duplicate conversion, pity and inventory overflow happen and where each counter persists.

Before tuning, compare attempts or time to the first usable item, duplicate rate, low-percentile purchasing power and the longest dry streaks. For a single independent drop at 20%, the chance of ten misses is `0.8^10` or about 10.7%. A guaranteed success by attempt ten eliminates that tail and changes supply. Compare the next sink as well as the drop itself.

Use [Balance Lab](balance-lab.md) for one target and one chance rule. For competing pools, changing eligibility, branching upgrades or multiple currencies, simulate with the real catalog. Keep monetization decisions in the existing [monetization review](../systems/monetization.md).
