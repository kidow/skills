# Balance experiments

Turn an uncertainty into a metric and decision. Examples include time to first upgrade, probability of a forced loss, strategy diversity and resource surplus at a milestone. Record the rules version, starting state, simulated horizon and target ranges from the design. Report unknown targets rather than inventing pass limits.

Run a small deterministic example against hand calculations. Compare conservative, greedy, exploratory and ineffective policies on matched seeds before scaling. Expand the sample until estimates are useful for the decision or the agreed compute budget is reached. Include denominators, spread, extremes and uncertainty. Do not drop failed or unfinished runs.

For [incremental games](../genres/incremental.md), compare active, absent and returning sessions, offline caps, reset timing and late-game affordability. Compare a long jump with equivalent short steps under identical rules. For [card games](../genres/card-tcg.md), swap starting order and decks, record draws and compare each matchup separately.

Replay outliers in the running game. Check pacing with people before changing tuning. Rerun matched seeds after changes and include fresh seeds to detect overfitting.
