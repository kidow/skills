# Records and rankings

## Decide scope before implementation

Reuse [market research](../discovery/market.md) and look up current comparable games. Inspect real result screens, board rules, player complaints and examples without competition. Cite the game, build or date, URL and observation. Separate observed features from inferred backend behavior. If evidence is missing, label assumptions.

Compare all four choices briefly. Recommend the smallest useful combination and explain exclusions, expected participation, fairness, accessibility, cost and support burden.

| Choice | Player benefit | When to reconsider |
|---|---|---|
| Omit | Preserve exploration or story pacing | Players want to revisit measurable challenges |
| Personal best | See improvement across attempts | A device or profile reset could erase meaningful records |
| Online leaderboard | Compare comparable performances with friends or a wider population | Sparse participation, moderation costs or incomparable rules undermine the result |
| Competitive rating | Estimate skill for fair matches | A score table suffices or the queue cannot sustain skill bands |

Present the proposal and evidence. Resolve routine details directly. Ask one consequential unresolved question at a time before public visibility, new server operations, spending or material changes to competitive eligibility. Reuse approved decisions. Offer seasons and prizes only when justified by play patterns. Record the decision and stop if omitted. For personal records alone use local [saves](../engineering/saves.md), the [catalog](../templates/leaderboard-catalog.md) and [results UI](../screens/leaderboards.md).

## Define comparable attempts

| Game | Candidate metric | Partition or normalize before comparison |
|---|---|---|
| Racing | Lowest valid lap time | Track revision, class, penalties, timing precision and compatible ghosts |
| Puzzle | Fewest moves, then elapsed time | Same board, undo, hints and definition of a move |
| Rhythm | Highest score or accuracy | Chart revision, difficulty, modifiers and scoring formula |
| Roguelite | Deepest floor, then score | Seed, rules, number of daily attempts and run completion |
| Incremental or management | Growth over a fixed interval | Starting resources, prestige, offline catch-up and paid boosts |
| Competitive matches | Verified result per match | Mode, team size and [rating pool](competitive-ranking.md) |

Split boards only for meaningful differences. Avoid fragmenting a small audience. Evaluate whether an assist changes the measured skill before restricting it. Explain restrictions before the attempt. A balance patch that invalidates comparisons needs an explicit migration or archived ruleset.

## Specify and prove scoring

1. Define start, finish, pause, reload, disconnect, forfeit and invalidation. Choose the authoritative clock and integer unit. Compare raw values before formatting. Never use zero to mean missing when zero can be valid.
2. Define best, latest or cumulative per player. For totals deduplicate event IDs. For bests compare in the correct direction and retain the previous value for feedback. Store personal bests independently from online acceptance.
3. Specify ties, secondary keys, percentile denominator and snapshot. For shared competition rank use one plus the number strictly better. Scores 90, 90, 80 yield 1, 1, 3. Use stable row ordering within ties without changing earned rank. Define cutoffs with tied players before offering prizes.
4. Test no prior record, equal, better, worse, precision collisions, overflow, interrupted save, reload, duplicate completion and outdated rules. Exercise a real attempt through results and restart. Reuse parameterized fixtures and the existing testing policy.

For shared scores follow [online delivery](../platforms/leaderboards.md). For time windows or ranked rewards use [operations](../live-ops/ranking-seasons.md).
