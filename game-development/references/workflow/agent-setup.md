# Project agent setup

Adapted from [MGD's game agent workflow](https://www.youtube.com/watch?v=qtIUFHhdBBg). Apply each practice when its problem appears. Keep the project's existing test framework, art approvals and release controls.

## Durable instructions and decisions

For a new game initialize before scaffolding. Use [one AGENTS.md](../templates/game-agent-rules.md) at the game root. Never create a CLAUDE.md or change global settings as part of this workflow. For a confirmed new game starting with planning notes, use the template once if initialization conservatively deferred creation. For an existing game inspect current instructions including nested overrides. Suggest only a missing file or missing clauses. Do not rewrite, consolidate or remove the owner's rules automatically.

Confirm each active client can see the governing rules, including [Codex scope](https://developers.openai.com/codex/guides/agents-md/) and [Claude instruction discovery](https://code.claude.com/docs/en/memory). If discovery is unavailable, explicitly read AGENTS.md at session start. Keep only durable constraints, tested project commands and review boundaries there. Keep dated decisions beside their tasks in existing notes. Preserve the owner's exact safe wording, affected paths and superseded decision. Never publish private conversation, credentials or sensitive data in the repository.

## Handoffs between sessions

Use the current agent for routine work. If delegation is authorized and available, assign by capability. For example, Claude can coordinate gameplay and Codex can prepare an art candidate. In a single session use the same checks yourself and disclose the lack of independent review. Do not start additional agents, transmit files, spend credits or commit merely because this guide describes a handoff.

| Handoff field | Required content |
|---|---|
| Read first | Applicable instructions, task note, approved examples and current baseline |
| Goal | Owner's safe original wording and the observable outcome |
| Boundaries | Allowed files, prohibited edits, manual changes, budget and stopping condition |
| Delivery | Candidate location, runtime capture, exact checks and expected result |
| Return | Actual changed paths, command and test count, Pass / Fail / Not run per check, proof and blockers |

For concurrent sessions partition write scopes, for example character sprites, HUD and effects. Keep shared scenes and the final merge with one integrator. Inspect the actual diff against the handoff and intervening edits. Rerun reported checks and view or listen to the rendered result in context. Rebuild pixel concepts at the approved grid and palette before acceptance. Resolve ownership conflicts before merging. Commit only when requested.

## Verification sequence

1. Use [P0, P1 and all](../../scripts/usage.md#change-based-tests) with the existing [targeted strategy](../testing/targeted.md). Exercise real controls through [seeded bots](../testing/automated-play.md#combat-coverage) for relevant systems. For a puzzle, substitute a legal move trace and an unsolved or recovery path.
2. For performance work use a [fixed workload and differential replay](../optimization/profiling.md). Confirm outcomes first, then compare timings under identical conditions. Avoid converting the video's enemy count, time budget or test counts into project targets.
3. Report automated results, actual interaction, screen and sound observations, missing evidence and approvals separately. A blocker or no discovered tests means Not run. A failed assertion means Fail. Fix the failure and repeat the affected checks. Keep the original failure evidence.

## Bounded creative review

Use for an unresolved, reversible art or environment problem when another pass could help. Prefer deterministic regression checks for code. Never start an unattended overnight loop. Set the goal, approved comparison scene, iteration cap, time and cost ceiling, plateau rule, hard failures and rubric before starting. Without a cap or usable reference, stop after a single proposal. Honor existing spending and delegation permissions.

1. Preserve the baseline and a recoverable snapshot of each attempt outside shipping paths. Log iteration, input revision, change and rationale, cost, preview, defects, scores and decision. Reuse existing review records and discard disposable intermediates only after the selection is recoverable.
2. Measure hard constraints first. Check stray pixels, disconnected outlines, palette violations and competing brightness where applicable. Reject a hard failure even if its subjective score is high.
3. When permitted, give two independent fresh reviewers only the anonymized result, rubric and approved references at game scale. Withhold prompt, prior scores and author preferences. Rate each criterion on the same predefined scale, including style match, readability and generation artifacts. Keep individual findings and average per criterion. Flag divergent judgments for human review. Never count a repeated self-review as independent evidence.
4. Stop at the agreed threshold, a plateau, a hard blocker or the first exhausted limit. Present the best viable result beside the baseline and any materially different earlier favorite. If none passed, show unresolved defects. Let the owner select an earlier iteration, revise the rubric or decline. Preserve the selected version and recheck it in play. Never replace a manually edited source or treat a score as approval.

Source guide by chapter: [rules](https://youtu.be/qtIUFHhdBBg?t=36), [handoffs](https://youtu.be/qtIUFHhdBBg?t=123), [tests](https://youtu.be/qtIUFHhdBBg?t=182), [performance](https://youtu.be/qtIUFHhdBBg?t=267), [loops](https://youtu.be/qtIUFHhdBBg?t=358) and [parallel work](https://youtu.be/qtIUFHhdBBg?t=471). See also [Anthropic's long-running application experiment](https://www.anthropic.com/engineering/harness-design-long-running-apps).
