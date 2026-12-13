# Ranking periods, rewards and corrections

Use for time-limited boards or rank-based rewards. Propose a season only when comparable games and expected participation support recurring competition. Compare it with permanent bests and a rolling view. Estimate moderation, disputes, content cadence, service cost and support coverage. Ask one unresolved decision at a time before committing operating obligations, resets or prizes.

## Publish rules before entry

- Define immutable period ID, authoritative time source, start inclusive and end exclusive, display timezone and countdown. Specify whether start, finish or receipt determines eligibility. Set a late-arrival policy for offline attempts, outages and matches spanning the cutoff.
- State which values persist, archive, reset or partially carry over. Treat personal bests, visible tier, matchmaking skill and season points independently. Keep historical standings under their original rules version.
- Specify qualifying population, minimum participation, ties at prize boundaries, verification, disqualifications, claim deadline and appeals. For percentiles define denominator and rounding. Model reward supply including ties through the [economy](../systems/economy.md). Avoid granting power that predetermines the next competition.

## Close and recover

1. Close new entries to the old period. Keep the next period independent. Mark the old table provisional while eligible late results and disputes are reviewed.
2. Freeze a versioned snapshot from verified results. Reconcile eligible count, disqualifications, ties and prize totals. Retain enough evidence to reproduce the outcome under the retention policy.
3. Finalize and distribute from that snapshot. Use a durable receipt per period, board, player and reward slot. Reconcile interrupted grants before retrying. A corrected snapshot must not grant the same slot twice.
4. Archive standings and open the new period under its own ID. Verify the first accepted record, prior history and returning player state. Avoid destructive clears that remove audit evidence.
5. For a disputed result, document the decision, rebuild affected standings, compare entitlements with issued receipts and propose corrections. Follow approved remediation rules. Ask before unapproved revocations or material changes. Notify affected players through authorized channels.

## Rehearsal and monitoring

Use a controlled clock. Test just before, exactly at and just after cutoff, local time changes, a tied final prize, delayed validation, outage during close, duplicate settlement, interrupted claims and correction after payout. Run close twice and compare receipts. Verify support can recover without editing production data during testing.

Track eligible participation, concentration near cutoffs, rejected and pending results, unresolved disputes and missing or duplicate grants where data collection is approved. Investigate anomalies before tuning future periods.
