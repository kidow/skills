# Scope, evidence and delivery checks

Use this with the [development checklist](checklist.md). The agent maintains these local files in docs/game and refreshes the [offline dashboard](../../scripts/usage.md#local-dashboard). Never infer approval from a passing script. For an existing project preserve the records, fill new fields from known decisions and reopen only checks whose evidence is missing or affected. Keep prototypes playable while later checks remain open.

## Scope

At planning time write delivery.json from the agreed brief. Ask one question at a time for unresolved decisions. A missing or invalid scope leaves delivery.scope open. The following example describes a small private game.

```json
{
  "targets": ["Desktop browser"],
  "content": "code",
  "code_reason": "A single room and its switches are implemented entirely in code.",
  "balance": "play",
  "ai": false,
  "public": false,
  "online": false
}
```

- List the distinct targets for this artifact. Use the names consistently in test records. For separate platform packages keep separate candidate records and check each package in its own build workspace. Retain the prior reports with their approvals.
- Choose `export` for structured data including items, maps, quests or locale tables. Point [content.json](../content/integration.md) at the actual game export. Compare the loaded result in play. For `code`, record why there is no separate data export in code_reason and prove the rule with an automated check and a playable example. Reconcile any existing export configuration before switching.
- Choose `simulation` if the core loop depends on economy, progression or chance. Otherwise choose `play`. Keep observed [owner feedback](../mechanics/playtest.md) in [balance.json](../mechanics/balance-lab.md) in both modes. For a simulation include paired scenarios or project-specific model results. The default review includes enjoyment, confusion and willingness to retry or continue. No additional approval meeting is required.
- Set ai for gameplay decisions made by enemies, allies or simulated agents. Set public for planned public distribution. Set online for a game that relies on networked play or a live service. Static web hosting alone does not imply a game server. A private online game still needs operations and retirement planning.
- Define [multiplayer scope](../multiplayer/records.md) independently. Networked and hybrid sessions require online delivery. Couch-only play can run entirely offline.
- When no guide describes the loop, agree on the decision, state change and ending. Add `custom` to the Genre line of progress.md and add a `custom` string describing that loop in delivery.json. Review custom.design and custom.verification against its digest. Keep matching standard genres. Unknown IDs remain open.

## Evidence by scope

Set the single Version field in progress.md to the tested build ID used by quality.json current.build. Use a unique ID for each release candidate. Keep the public version label separately if needed. Update audit.md and checklist.md from actual observations. Run the dashboard command to see current input digests, even before verification.

| Checklist ID | Applicability and required evidence | Digest for @input |
| --- | --- | --- |
| delivery.scope | Always. Record the brief and reasons for exclusions, such as private offline practice with no AI. | Scope |
| delivery.mechanics | Always. Exercise a [decision and its boundaries](../mechanics/index.md) and failure recovery. | None |
| delivery.content | Always. Check the actual export and runtime result or record the code-only alternative test. | Content or code rationale |
| delivery.playtest | Always. Record the owner's play session and resulting decision. | Playtest |
| delivery.balance | Core economy, progression or chance. Compare tails, limits and actual play. | Simulation |
| delivery.ai | [Gameplay AI](../mechanics/ai.md). Verify information limits, understandable responses and recovery. | None |
| delivery.build | Always. [Reproduce, install and recover](../delivery/builds.md) on targets. | Target |
| delivery.submission | Public. Verify [channel preparation](../delivery/submission.md) per channel. | Target |
| delivery.acquisition | Public. Record a minimum [promotion plan](../delivery/acquisition.md) with audience, proof and evaluation. | None |
| delivery.operations | Public or online. Verify a [support route, escalation and rollback plan](../delivery/live-ops.md). | None |
| delivery.online | Online. Test [authority, compatibility, failure and capacity](../delivery/online.md). | Target |
| delivery.preservation | Online. Rehearse [retirement and remaining access](../delivery/preservation.md). | None |

Every displayed delivery row requires an actual result at full audit. Inapplicable work stays outside the inventory. Record the reasoning in delivery.scope. For plans, verify preparation with local evidence. Costs, uploading, publication, player contact and live changes each need authorization for that action. A private community is a [separate decision](../community/index.md).

Use the following pattern in checklist.md. Replace every example and placeholder. For digests use the full lowercase SHA-256 displayed on the dashboard. Append @input last, after any tracked @sha256 sources. Omit it for rows marked None.

    - delivery.content | Verified | Test S4 opened both switches and restored the gate after reload @sha256:HEX:src/room.js @input:HEX
    - delivery.playtest | Verified | Owner session b12 wanted another route and missed the sign. Retest its contrast @input:HEX
    - delivery.mechanics | Verified | Test M3 blocked a double pickup on the same tick @sha256:HEX:src/pickup.js

During development reuse unaffected checks. Evaluate dependencies, including changed rules, imported data, assets, build settings and targets. Track small files via @sha256 and explicitly reopen untracked impacts. A changed digest means inspect, retest and record a new finding. Never replace a hash merely to clear a warning. Playtest and simulation digests are independent. To retain an older session on an unchanged rule, explain why it still applies and retain the already reviewed source hash. If that evidence is missing or the behavior changed, repeat the affected check. Keep historical fixes in the regression record and active retests in quality.json.

## Release candidate

Use the [candidate test plan](../quality/release.md) for initial release and each update. Release checks are separate from game development totals. The dashboard shows the latest local QA records. Only release-check compares the actual artifact. The agent runs these commands from the game root with the installed skill path.

1. Freeze the build. Run `python3 SKILL_DIR/scripts/game.py digest dist/` on the complete output or pass a self-contained package. Keep all records outside the package. Set Version and quality.json current.build to its unique ID. After real tests set current.sha256 and the single SHA256 line in release-checklist.md to the artifact digest.
2. Refresh the actual play routes and captures. For **each** declared target repeat the critical route including recovery, a physical device run with model and environment, and package checks including installation, upgrade or first-install boundaries, launch and shipping settings. Record only observed passes. Missing hardware, a simulator or a failed test leaves that run open. Continue independent work.
3. Write a dated release-report.md with detailed results, links to evidence, remaining risks and a summary in the following format. Use the full artifact digest in place of HEX. Give each target one row per kind. Use Fail or Untested until retested. Keep prior attempts in the detailed results. Do not put vertical bars inside fields.

        Build: b12
        SHA256 HEX
        - Run | Desktop browser | core | Pass | b12 | HEX | Route A, failure and retry restored the gate, run 14
        - Run | Desktop browser | device | Pass | b12 | HEX | Physical laptop, browser and OS recorded in run 15, input and resume passed
        - Run | Desktop browser | package | Pass | b12 | HEX | Clean load and cached upgrade kept saves, no debug controls, run 16

4. Complete every release-checklist.md item and present the report, exact build, digest and remaining risks to the owner. Compute the report digest with `python3 SKILL_DIR/scripts/game.py digest docs/game/release-report.md`. After explicit acceptance, add one unbulleted line `Owner approved REPORT_HEX | dated decision reference` in release-checklist.md. Replace REPORT_HEX with the report digest. Never generate consent. A changed report invalidates that decision. A replacement candidate requires all three fresh runs on each target, a new report and fresh approval.
5. Run `python3 SKILL_DIR/scripts/game.py release-check dist/` on the same artifact. Fix gaps and refresh the dashboard. A matching record confirms consistency only. Inspect the proof, verify the owner's actual decision and request separate permission before uploading or publishing. After authorized rollout, check the live build and follow [support and recovery](../delivery/index.md).
