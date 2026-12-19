# Support players and recover from failures

Every public release needs a reachable support route and a recovery plan. A small offline game may use an approved contact address, local diagnostics, known issues and a tested patch procedure. Add remote monitoring, moderation, on-call coverage and event operations only for the services actually offered. [Discord](../community/index.md) remains optional and separately gated.

## Set the minimum support plan

- Name the support owner, backup, available hours, languages, response expectations and escalation contact. Show where a player can find help when the game cannot start. Avoid promising continuous coverage without staffing.
- Draft a report form requesting build, platform, impact, reproducible steps, expected result, observed result and a safe contact route. Offer a redacted log or image when helpful. Never request passwords, tokens or an entire account archive. Route sensitive issues privately.
- Assign a local issue ID. Connect duplicate reports to the same defect and track affected versions, workaround, owner, next update and confirmation on the fixed build. Keep personal details out of public notes and dashboard evidence. Maintain [troubleshooting](../live-ops/troubleshooting.md).
- Rehearse one report end to end. A fresh player cannot resume a save after updating. Locate the build, preserve a copy, reproduce, test recovery and confirm continued progress after another restart. Draft the player response and record the evidence.

## Prepare the release watch

Choose a baseline from an earlier verified build or a controlled rehearsal. For each important signal record its source, affected platform, denominator, comparison window, minimum sample, threshold, action and owner. If measurement is unavailable, schedule manual checks and label the gap. Follow [approved diagnostics](../live-ops/operations.md) before any remote collection.

| Signal | Check | Example decision |
| --- | --- | --- |
| Launch failures | Failed launches per observed attempt by build and device | Hold expansion if a supported device cannot reach play |
| Save or purchase integrity | Compare durable outcomes with accepted actions | Treat a confirmed destructive write or duplicate charge as urgent even at low volume |
| Online availability | Successful joins per attempt, queue time, tail latency and backlog | Stop expansion if agreed service limits are exceeded for the agreed window |
| Support pressure | New reports per affected build, unresolved age and common steps | Escalate recurring blockers and correct misleading known-issue guidance |

Before rollout identify who can halt distribution, disable a feature, restore service and authorize player communications. For a remote switch record safe defaults, expiry, owner and cached behavior when configuration is unavailable. Test both switch directions privately. Use a limited audience when the channel permits it. Compare each expansion with its baseline and define the next decision time.

## Run an incident drill

1. **Detect and classify.** Record first observation in UTC, candidate and live versions, scope, impact and confidence. Escalate ongoing data loss, unauthorized access, payment errors or inability to play immediately. Assign one incident lead and a decision log. Give isolated cosmetic defects an owner and scheduled review.
2. **Contain.** Follow the approved response plan within granted authority. Pause expansion or affected writes where safe. Preserve relevant evidence and recoverable copies. Avoid destructive restoration over newer saves. Draft a status update stating what is affected, the safest player action and the next update time.
3. **Choose recovery.** Test whether the previous build reads newer saves, remote data and content. Roll back only when compatible and authorized. Otherwise isolate the feature or prepare a forward fix. For service recovery compare actual downtime and lost progress against [agreed recovery limits](online.md). Obtain separate approval for compensation or live data changes.
4. **Prove recovery.** Reproduce the original failure on a copy, test the fix and adjacent paths, verify one durable outcome per action and check a clean client. A new binary requires fresh [candidate review](../quality/release.md). Obtain authorization before distribution or external updates.
5. **Close.** Confirm affected cohorts have recovered over the agreed window. Record the timeline, cause, remaining player impact, owner and due date for one prevention task. Add the smallest regression test that catches the failure. Connect support cases to the verified fix.

For timed content rehearse start and end across time zones, stale clients, interrupted downloads, reconnect after expiry and duplicate reward claims. Record schedule, content version, eligibility, claim deadline, fallback, rollback owner and settlement verification. Use [season guidance](../live-ops/ranking-seasons.md) only when rankings apply.
