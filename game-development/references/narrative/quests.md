# Quest states and out-of-order progress

Define the player-facing reason, trigger, prerequisites, objective evidence, optional steps, failure policy, reward ID, changed world and exit. Separate an observed fact from accepting a quest. Keep main progress independent of optional steps unless explicitly communicated.

| Situation | Expected behavior |
|---|---|
| First meeting while beacon dark | Offer objective and mark the route |
| Beacon restored before meeting | Acknowledge completion and offer settlement immediately |
| Keeper unavailable | Expose an alternate handoff or an explicit outcome |
| Already rewarded | Repeat contextual dialogue without another payment |
| Save between completion and handoff | Restore the correct objective and remaining claim |

Link chained quests by persistent facts. Define abandonment and reentry for each stage. Commit reward and claim record together. Verify cancellation, rejected offers, partial completion, conflicting faction choices and simultaneous completion of linked objectives.
