# From a blank folder to live operation

For early stages follow [game discovery](game-discovery.md) and keep [one next action](priority-selection.md) visible. Verify the [vertical slice](vertical-slice.md) before expanding production and base the [forecast](production-readiness.md) on measured repeat work where applicable.

Choose the smallest path that still proves the requested outcome. A prototype stops after a working cycle. A small game can combine planning with discovery, use its first polished round as the slice, and test alpha and beta together. A medium title estimates content throughput from a representative slice. Add service capacity, migration, moderation and incident rehearsals for large online projects. Size never waives applicable distribution obligations.

Read existing records before assigning a phase. Start at the earliest unsupported dependency relevant to this request. At each transition record the evidence, unresolved risk and next test in [project records](../templates/records.md). Keep unknowns open. If human feedback is unavailable, continue reversible work where appropriate and label the hypothesis untested.

| Stage and entry | Question and work | Evidence to advance | If missing |
|---|---|---|---|
| Discovery, idea or blank folder | Who wants this and why? Use [brainstorming](brainstorming.md) and [market research](../discovery/market.md). Check intended distribution early. | Player promise, differentiator, time and platform constraints | Narrow to one decision worth trying |
| Pre-production, promise selected | What is in scope? Draft the [brief](game-design-document.md), choose engine, map dependencies and cut list | An executable plan with budget, first test and biggest risk | Spike uncertain export or input first |
| Prototype, core brief confirmed | Can players make the intended decision and experience the intended feeling? Use [prototyping](prototyping.md) and [playtesting](playtesting.md) | Automated checks, two working cycles, firsthand owner feedback supporting the premise and verified fixes | Stay in prototype while awaiting feedback. Change one rule and retest if the premise fails |
| Vertical slice, viable loop | Can the team deliver and reproduce the desired quality? Finish one representative path with UI, art, audio, content and saving as applicable | Packaged slice on target, observed cost per unit and revised forecast | Cut or simplify expensive dependencies |
| Production, viable estimate | Can content scale? Schedule batches by dependencies, validate every import and replay a representative path per batch | Required systems integrated and planned paths playable | Freeze additions and address blockers |
| Alpha, complete feature set | Can players finish? Exercise all required paths, recovery, settings and persistence | Start-to-finish record and triaged issue list | Reopen missing features and cut optional scope |
| Beta, content complete | Does the intended audience succeed on supported devices? Run accessibility, language, performance, upgrade and regression passes | Acceptance matrix with responsible owners and explicit exceptions | Fix and repeat affected cases |
| Release candidate, scope frozen | Which exact build may ship? Run [quality](../quality/release.md), [audit](audit.md), rights and channel checks | Owner-approved test report for this artifact, no open blockers and recovery rehearsal | Hold submission for fixes, missing critical evidence or pending report approval |
| Launch, owner authorized | Which channel and audience? Follow [publishing](../publishing/index.md). Distinguish upload, review, approval, activation and public availability | Independent install or clean visit from the live listing, support route and observed version | Record the actual pending state or halt rollout |
| Live, public build | What is breaking or worth improving? Use [operations](../live-ops/operations.md) | Evidence, owner-approved update scope, patch notes and follow-up results | Handle critical incidents immediately. Hold routine changes for plan approval and retest before release |

## Review each feature with the owner

Apply this loop within every implementation stage, including a small game. Plan batches for scheduling, but present one independently reviewable feature at a time. For example, show a working inventory transfer with its UI and save behavior together before starting a crafting system.

1. Exercise the expected behavior, an edge case and affected existing paths. Apply [bug triage](../quality/release.md). Fix critical defects immediately. Record other issues in priority order and disclose their impact at handoff. Keep failed acceptance criteria open.
2. Show the result in a form the owner can assess. Provide a playable build and short reproduction steps for interaction, a comparison for visuals, a playable clip for sound or an observable before-and-after test for internal behavior. State what remains unverified.
3. Record the feature as awaiting feedback and ask one focused question. Pause before the next feature. A passing test or silence cannot substitute for the owner's response.
4. Apply requested changes within the agreed scope, retest and show the revised result for confirmation. Record acceptance and the reviewed version before moving on. If the owner accepts the first result, continue without asking twice.
5. Apply the [version and changelog rules](versioning.md) once per accepted change. In a Git-managed game project, automatically create one local commit for the accepted feature and its version records once its tests pass. Do not ask for separate commit approval. If checks fail or remain unverified, keep the commit pending and explain why.

Inspect the working tree and index before editing and again before committing. Review the feature diff, include its tests and relevant records, and preserve unrelated changes even when already staged. If overlapping edits cannot be isolated safely, ask how to separate them. Verify the resulting commit and report its short ID. Never infer permission to push from feature acceptance. If the project has no Git repository, report that no commit was made and ask before initializing one.

Keep existing asset replacement and baseline approval rules in force. Combine the feature review with a prototype playtest when the same playable result answers both questions. Do not infer that technical acceptance proves enjoyment.

## From core brief to detailed design

Confirm the target player and device, intended feeling, main action, meaningful choice, feedback, round ending or stopping point, and the smallest experiment that could disprove the idea. Name what is out of scope. Include only the story, map, art or audio detail essential to that experiment. Leave other decisions open.

Record what players actually did and said alongside the prediction. Two successful automated runs establish mechanical behavior only. While player evidence is pending, keep the prototype playable and prepare the test. When observations support the idea, expand the brief into detailed rules, content counts, narrative, level layouts and production estimates as applicable. If observations contradict it, revisit the specific assumption and confirm any change to the agreed premise.

For a forecast, multiply remaining comparable units by measured effort per unit, then add integration, QA and external lead times separately. Re-estimate after each batch. Never convert an unknown review duration into a guaranteed release date.
