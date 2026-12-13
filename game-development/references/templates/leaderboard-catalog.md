# Record and leaderboard catalog

Reuse an existing project record. Keep one definition per board or comparable ruleset. Link derived UI, provider mappings and parameterized checks. Omit unused sections. For an omitted feature record only the decision and revisit trigger.

## Decision

Record comparable games, dated links, observations, evidence gaps, audience, alternatives, recommendation, exclusions, cost and unresolved owner decisions. Distinguish personal records, online standings and skill estimates. Record approval scope and review triggers.

## Worked example: personal time trial

| Field | Example |
|---|---|
| Identity | garden.route.a, rules revision 2, standard route, profile-local |
| Intent | Encourage route practice without public competition |
| Eligibility | Start on first movement, finish after all checkpoints in order. Exclude paused time. Abandoned attempts have no score. |
| Metric | Active elapsed milliseconds, integer, lower wins. Format as minutes, seconds and milliseconds. |
| Update | Keep minimum per profile and revision. Ties retain first receipt. Preserve the previous best for feedback. |
| Persistence | Commit once per attempt ID. Reload the same profile on restart. Archive revision 1 after route changes. |
| Presentation | Results and route selection. No global rank, provider, season or prize. |
| Acceptance | 65000 then 62000 shows 3 seconds faster. Replaying the second event, tying, then finishing in 64000 leaves 62000. Restart and verify. |
| Evidence | Proposed example. Attach actual test ID, build, observation and open risks in the project. |

## Conditional extensions

- **Online:** provider and environment IDs, account binding, audience, consent, authoritative result, validation, offline eligibility, update policy, tie and percentile rules, paging, support and deletion.
- **Rated:** pool, model version, inputs, placement, confidence, queue limits, tier boundaries, disconnects, review and correction policy. Link simulation evidence.
- **Seasonal or rewarded:** period, timezone, eligibility timestamp, grace period, snapshot, tied cutoff, payout receipt, carryover, appeal and owner decisions.

Example shared-board fixture: four verified scores 120, 100, 100, 80 in descending order yield ranks 1, 2, 2, 4. Under a shared top-two-ranks policy, three players qualify. A pending 130 must not change finalized payouts. Confirm projected cost before adopting this rule.
