# Competitive ratings and match quality

Use only when estimating skill or designing ranked progression. Separate the matchmaking estimate (MMR), visible tier, seasonal points and ordinal position. State which values affect opponents, promotion and rewards. Do not derive skill from time played alone.

## Model choice

- For straightforward head-to-head outcomes, prototype Elo. With scale D and pre-match ratings A and B, use `expected = 1 / (1 + 10^((B - A)/D))` and `delta = K * (actual - expected)`. Equal ratings, K = 20 and a decisive win give +10 and -10 under symmetric updates. Test draws as 0.5 when allowed.
- When inactivity and confidence matter, compare [Glicko-2](https://glicko.net/glicko/glicko2.pdf). Store rating, rating deviation and volatility. Define rating periods, empty periods and provisional display. Reproduce the author's example before tuning.
- For teams or multiple finishers, specify party advantage, team aggregation, substitutions, ties and individual credit. Validate predictions against held-out matches or simulated known skills. Avoid counting one match as many independent wins without testing the bias.

## Play and progression

Define entry requirements, placement matches, uncertainty, inactivity and returning players. Specify tier boundaries, promotion and demotion, protection and whether a reset affects display or matchmaking. Explain consequential rules before queue entry. Confirm material tradeoffs with the owner one at a time.

Choose queue constraints for mode, region, latency, skill gap and party size. Define widening over wait time, hard limits and a low-population fallback. Keep consent for casual and ranked play separate. Define treatment of cancellation, disconnect, reconnect, abandoned games and disputed results.

Apply [verified outcomes](../platforms/leaderboards.md) once per match ID with a rules version. Capture participating accounts and pre-match state. Prevent partial team updates. For reversals, replay affected results in order or document a tested compensation rule. Explain corrections to affected players.

## Evaluation

Simulate equal opponents, upsets, repeated opponents, inactivity, new players, parties, sparse queues and abrupt skill changes. Compare predicted win chances with outcomes by cohort, queue wait percentiles, mismatches, rating drift and tier churn. Test threshold crossings, draws, duplicate results, late arrivals and corrections. Use [balancing](balancing.md) for approval of tuned values. Label simulations and verify actual matchmaking separately.
