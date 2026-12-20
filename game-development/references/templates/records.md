# Durable project records

Use the project's own conventions first. For a sustained new project keep a compact docs/game/progress.md. Split out the sections below only as they become useful. Keep design decisions and results separate. Avoid secrets and personal data. Optional [tool instructions](../../scripts/usage.md).

## progress.md

Use the following labels on single lines for check-progress. Replace the examples with actual project details.

- Goal: Player can reach the ferry without meeting the keeper.
- Stage: Prototype, testing alternate routes.
- Version: b12
- Evidence: Route A passed, route B blocked at the gate. Record build and evidence location.
- Last test: Record revision, target, exact command and observed outcome, or explain why untested.
- Risks: Track open decisions, dependencies, affected content, current reference revision and owner.
- Next: Reproduce the blocked route from a clean save.

On resume, compare the recorded revision, actual files and observed tests. Reopen claims invalidated by changes. Preserve history and replace obsolete next steps.

## Dashboard inputs

Maintain [discovery.json](../workflow/priority-selection.md#dashboard-record) during initial development. Align Next, Active, the current task and the top priority. Link existing research, prototype and decision evidence instead of duplicating logs. Retain the early findings when the current milestone moves on.

Maintain the [scope and evidence records](../workflow/delivery.md) for the current targets. Use the same unique build ID in Version and quality.json. Link the actual content export, direct play observations and applicable simulation results from their checklist rows.

Maintain [quality.json](../../scripts/usage.md#playable-builds-and-quality) as a compact evidence summary. Link existing records and avoid duplicate logs. Keep private payment and provider details outside dashboard inputs.

Plan the full route to the agreed endpoint in milestone order. Give each milestone a stable ID, goal and observable exit condition. Detail only the active milestone. Keep Stage as the human-readable summary and use Active for the exact milestone ID. In progress.md use these fields, with one row per milestone or task:

- Milestone: M1 | Prototype | Test route choice | Owner playtest supports the loop
- Milestone: M2 | Vertical slice | Finish one route | Exported route runs on target
- Milestone: M3 | Release | Deliver the approved build | Confirm live install
- Active: M1
- Task: M1 | Done | Sketch the ferry route | Route plan approved
- Task: M1 | In progress | Test both crossings | Two runs recorded

Adapt the stages to project size. Avoid vertical bars within field values. Preserve completed tasks with their original IDs. Before changing Active, record the exit evidence, move unresolved work explicitly or defer it in the backlog, and update Stage and Next. Reassess the remaining milestone goals before expanding the newly active stage. If a stage is reopened, revisit its task statuses.

Keep a compact dashboard summary in progress.md, even when a separate tracker owns the full history. Use one line per current feature, open bug or pending decision. Replace these illustrative values with actual records. Use the project's language for values and retain the field labels.

- Project: Ferry crossing
- Genre: Puzzle
- Feature: Boarding | 2/3 | Testing | Reload case pending
- Feature: Lantern | ? | Awaiting approval | Owner playtest needed
- Bug: Critical | B-12 | Gate stays locked after reload
- Decision: Choose the revised gate layout

Count only completed acceptance checks against a defined total. Use ? for unknown scope. A complete check count does not imply owner acceptance. Keep completed features visible. Remove resolved bugs and decisions from this summary after recording their outcome in the detailed log. Use a single line such as "- Bug: None" or "- Decision: None" only after explicitly checking that list. Missing data stays unknown. Keep secrets and personal information out of the summary.

Refresh the asset review record before rendering the [dashboard](../../scripts/usage.md). Check that recorded counts, blockers and the next step match the project. If Python is unavailable, maintain an equivalent standalone HTML file manually.

## game-design.md and art-direction.md

Document player promise, audience, one round, controls, failure and recovery, rules with examples, excluded features, content counts, learning curve and acceptance criteria. Attach relevant story state, level graph, palettes, framing, shape language, sound cues and approved asset examples. Link stable IDs instead of duplicating canon.

## technical-design.md and decisions.md

Record platform, engine version, build and export commands, state ownership, save schema, services, offline behavior, resource budgets and test targets. For each consequential decision record date, alternatives, reason, impact, owner and trigger for reconsideration.

For a conflict, distinguish approved constraints from draft ideas. Record the source, requested behavior, proposed alternative and affected IDs. For example, if established lore forbids electronics and the requested phone provides remote messages, suggest a paired enchanted journal. Ask before substituting it. Do not infer a restriction from the genre alone.

After the decision, distinguish a scoped exception from a global rule change. Retain the previous decision and link its successor. Update affected content, cues, text, saves and tests as applicable. Reopen dependent reviews and replay the affected paths before marking them verified.

## roadmap.md and balance.md

For each milestone list deliverable, dependencies, estimate range, cut order and exit test. For each tunable record unit, baseline, target, scenario, expected change and measured result.

## Costs and approvals

Before a purchase, subscription, paid API call or billable infrastructure change, check the provider's current pricing and applicable account limits. Record the source, date, currency and assumptions. Explain the need and compare a viable free alternative, including its trade-offs. If none fits, explain why and offer a reduced-scope option.

Show one-time purchases separately from fixed recurring charges and estimated metered usage. For variable costs, show the unit price, expected volume, free allowance, overage risk and spending limit. Avoid counting metered costs twice in monthly totals. Flag uncertain taxes, automatic renewals and trial conversion dates. If pricing or remaining allowance is unknown, resolve it before proceeding.

Ask the owner to approve the specific action, amount or cap, billing period and renewal terms. Record the decision and actual charges when known. Reuse approval only within those bounds. Pause before exceeding them or changing the terms. Never store payment credentials in project records.

## Release scope and backlog

Keep the [comparison evidence](../screens/research.md), [screen inventory](../screens/index.md) and [settings records](../settings/index.md) together in existing planning records. Link stable IDs from implementation tasks and playtest evidence. Reconcile included, deferred and excluded items at each milestone. Surface unresolved decisions individually.

Use the existing tracker or a section of the roadmap. For a small project a short list in progress.md is enough. Record the approved release goal, required features, acceptance tests, exclusions and cut order separately from uncommitted ideas. Keep the prototype scope distinct from the first public release.

For each idea capture a stable ID, player problem, evidence, expected benefit, smallest useful version, dependencies, effort range and uncertainty. Include content, integration, testing and ongoing support in the estimate. State what slips or must be cut to fit it. If effort is unknown, identify a small experiment instead of promising a date.

Review candidates at milestone boundaries or when new evidence changes urgency. Recommend including, deferring or dropping each with a reason. Raise urgent blockers promptly. Repairing a violation of an existing acceptance criterion is a fix, not an optional feature. Do not delay ordinary fixes for a backlog review.

Example: a leaderboard might encourage repeat runs but adds identity, score validation and support costs. Compare it with local personal bests and deferring both. Keep the current release intact while the decision is open. After approval, record the decision, update milestones and acceptance tests, and reopen affected checks.

## playtest-results.md and known-issues.md

Keep a short [test result](../testing/strategy.md) for each game change in existing records. Link failure and milestone evidence by build and scenario. Track substitute checks separately from outstanding runtime or device verification.

Record anonymous session ID, build, task, observation, interpretation, follow-up test and status. Give each issue reproduction steps, expected and actual results, affected versions, severity, owner and regression evidence.

## release-checklist.md

Use the [candidate report format](../workflow/delivery.md#release-candidate) for the three required runs per target, package digest and owner decision. Reopen these checks on every candidate.

Track channel, version, artifact digest, build environment, verification matrix, content rights, disclosures, listing, account readiness, review state, external authorization, recovery steps, support and live smoke test. For each check include status, evidence path, date and owner. Keep pending items visible after submission.
