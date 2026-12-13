# Moment-to-moment choices and outcomes

Describe one round in player terms. What do I see? What can I decide? What changes immediately? What makes me try again or stop? For open-ended games, describe a self-directed goal and a safe stopping point.

Draw the transition from ready to active to outcome to retry. For each transition, specify valid input, visible feedback, and what resets. Test conflicting events on the same tick and repeated confirmation.

## Consistency across systems

For each change trace one action through inputs, rules, content, presentation and persistence. Establish one authoritative definition of costs, names, thresholds and cooldowns. Derive previews, tooltips and summaries from it. Never copy a number into UI strings when the rule can supply it.

| Change | Dependencies to inspect | Reproduction |
|---|---|---|
| Movement speed or jump timing | Camera, animation stride, path timings, tutorial and existing map gaps | Replay the tightest route with the old and new values |
| Ability duration or stack limit | Status icon, timer display, AI, save schema, cancellation and audio loop | Refresh on the final tick and restore during the effect |
| Item identity or capacity | Inventory, equipment, crafting, shops, trade, quest text and older saves | Change a full bag, cancel midway, then reload |
| Reward odds or guarantee | Drop table, displayed probabilities, duplicate policy, achievement and tally | Force each boundary and replay the claim |
| Story fact or faction threshold | Dialogue, map markers, access, ambient cues and endings | Visit in alternate order with an older save |
| Seasonal reset | Event clock, daily rollover, ranking, rewards and pending claims | Cross the boundary offline and reconnect twice |

Record the affected IDs and evidence paths in project progress. Reopen previous verification when a dependency changes.
