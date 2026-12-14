# Inventory and equipment

Choose a list for comparison, a grid for spatial recognition or a spatial bag when placement itself is gameplay. Record ownership, storage, slot compatibility, stack limits, weight, locked items and overflow. Keep unique item IDs separate from sorted row positions.

## Interaction path

- Show capacity, active filter, sort direction and empty-state reason. Make reset discoverable. Preserve selection by identity after updates. Distinguish an empty bag from no matching results or pending data.
- On pickup show source, valid destinations and expected swap or merge. Provide select then move, split or equip without dragging. Cancel restores the original state. Resolve changes against current inventory before committing.
- For comparison show current and candidate items with the same units, affected slots, set bonuses, caps and resulting totals. Explain tradeoffs without implying every larger number is beneficial. Preview changes without altering the character.
- Define overflow behavior before a reward, sale reversal or unequip. Protect marked favorites and explain restrictions. Keep [quick slots](hud.md) synchronized and [inspection](tooltips.md) available on focus.

Test a stack of 8 moved onto 9 with a limit of 10. Under a fill-first rule the result must be 7 and 10 with 17 total. Check exact fit, full destination, repeated input, sort during transfer, canceled split, interrupted save and reconnect. No rejected operation should lose an item. Compare [Monster Hunter Rise loadouts](https://game.capcom.com/manual/MHRISE/en/switch/page/5/3).
