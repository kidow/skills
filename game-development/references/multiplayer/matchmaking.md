# Matchmaking when the population supports it

Start with [room discovery](lobby.md) for a group that already knows whom it wants to play with. Adopt automatic matching only when the player promise needs it. Keep [competitive rating](../systems/competitive-ranking.md) separate from search quality.

- Write hard constraints first. Match compatible builds and required entitlements. Respect blocks, cross-play consent, party integrity, supported latency limits and role feasibility. Keep private lobbies out of public search.
- Model one ticket per party revision. Define leader changes, ready checks, cancel, timeout, assignment, accept, connection failure and return to the party. Make acceptance idempotent. Resolve cancellation racing a match offer before allocating two seats.
- Estimate arrivals by region, hour, mode, input pool and party size. Replay a quiet queue and a peak queue. Compare wait percentiles, rejection rate, ping spread, premade advantage and unfilled roles. Show wait and cancel state even when the estimate is unknown.
- Widen only agreed soft constraints, such as preferred skill bands, in measured steps. Explain wider matches. Avoid silently switching modes or inserting bots. [FlexMatch expansion rules](https://docs.aws.amazon.com/gameliftservers/latest/flexmatchguide/match-rulesets-components-expansion.html) give an example of time-based relaxation and the interaction with backfill.
- Define the last fair backfill point, inherited resources, protection from a loss already decided, and who receives rewards. Test a leaver during loading and a late invite after settlement. Repeatedly offering an unwinnable seat should fail review.

Record decisions with the [Multiplayer page](records.md). Include a low-population fallback, such as a private rematch, and an exit route that actually removes the ticket.
