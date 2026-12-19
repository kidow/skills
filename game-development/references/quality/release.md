# Quality and release evidence

## Bug triage

Apply during development, testing and live operation. Record a stable ID, affected build and device, reproduction steps, expected and actual behavior, frequency, player impact, workaround, priority, owner and next review point in the existing tracker or known-issues.md.

| Severity | Player impact | Action |
|---|---|---|
| Critical | Crash, lost or corrupted progress, blocked required path, incorrect entitlement | Pause new feature work. Protect affected data, reproduce on a copy when necessary, fix immediately and verify recovery. If blocked, report the dependency and keep the affected release on hold. |
| Major | A feature is unreliable or severely degraded but progress remains possible | Schedule by exposure and cost to players. Prioritize frequent failures and weak workarounds. Resolve before accepting a feature whose required behavior fails. |
| Minor | Limited inconvenience with a reliable workaround | Record and schedule with related work. Reassess if reports accumulate or the issue affects accessibility. |

Severity describes impact. Use frequency, affected audience, recoverability and upcoming milestones to order work within a tier. A rare data loss remains critical. A subtle style mismatch still follows the asset review rules. Deferral never counts as verification.

Retest the original reproduction and a neighboring path. Add a regression case where practical. Record the fixed version and evidence before closing. For live incidents follow [recovery procedures](../live-ops/operations.md).

## Release candidate

For each candidate use the [build and report checks](../workflow/delivery.md#release-candidate). Preserve unaffected evidence during development. Repeat the core route and recovery, physical device runs and exported package tests for every new candidate on every applicable target. Missing hardware leaves a gap even after alternate checks pass. Keep working on independent tasks.

Check [shipped typography](../typography/testing.md) and [font rights](../typography/licensing.md) against the exact package. Remove unauthorized previews and verify the actual replacement on target devices.

Use the [milestone checklist](../testing/release.md) and [target matrix](../testing/compatibility.md) to select the required runs. Carry open verification gaps into the report.

Run the [debugging guide's shipping checks](../engineering/debugging.md) on the exported artifact. Include package inspection and runtime evidence in the release report. Block distribution if development controls or test data remain accessible.

Freeze a candidate ID, source revision, dependency lock, engine and export versions, build steps, artifact hash and target. Rebuild from a fresh checkout or temporary copy. Note any nondeterminism. Exclude debug shortcuts, credentials, private test fixtures and unused assets. Store symbols privately where needed.

| Risk | Exercise | Evidence |
|---|---|---|
| Rules | Automated boundary, simultaneous outcome, invalid input and fixed-seed tests | Case IDs and expected state |
| Integration | Fresh launch, first input, win or failure, retry twice, completion, quit and return | Build-specific capture or observed log |
| Data loss | Upgrade from supported old save, interrupt writes, fill storage, restore backup | Before and after state |
| Platform | Weakest supported device, controllers, suspend, offline, text overflow, reduced motion | Device and settings matrix |
| Resolution and layout | Minimum and maximum supported sizes, unusual aspect ratios, scaling, resize and orientation changes where applicable | Screenshots with viewport, safe areas, clipping and input alignment |
| Unexpected input | Rapid taps, held buttons across transitions, simultaneous inputs, focus loss, device removal and repeated confirmation | Reproduction steps, resulting state and duplicate action checks |
| Accessibility | Complete a core path using supported alternatives, muted audio, larger text and reduced motion | Observed task results and remaining barriers |
| Stability | Repeat loading, prolonged high-load scene, memory and frame-time trace | Measured values against agreed budgets |
| Delivery | Install the actual exported package outside the editor and rehearse recovery | Artifact digest and test record |

Add entitlement, backend compatibility and moderation cases where relevant. For each failure record reproducible steps, expected and observed outcome, affected audience, owner and retest. Treat startup failure, lost progress, broken required paths, wrong entitlements and unresolved release obligations as blockers. Prioritize other issues by impact and exposure. Never silently mark an unavailable device as tested. A changed artifact needs fresh evidence.

Test readability, glyph coverage, number formats, subtitles, remappable prompts, contrast and non-audio equivalents in the supported language. Observe a player completing the first task with relevant assistance enabled.

When adding a second language, inventory UI, dialogue, subtitles and text embedded in images. Extract strings into keys by meaning, retain the original language as fallback and preserve save identifiers. Test missing translations, substitutions, plural rules, overflow, font fallback and right-to-left layout where relevant. Replay core paths in each supported language.

## Report and approval

For multilingual releases include the [locale review record](../localization/templates/review-report.md) and resolve [linguistic release blockers](../localization/linguistic-qa.md) per affected locale.

For every release candidate, write a dated report in docs/game/release-report.md. If the project uses an existing QA tracker, include a local summary and reference its detailed evidence. Identify the exact version, digest, targets and test date. List one row per scenario and environment with expected behavior, observed result, status, evidence link, severity and next action. Label physical devices, emulators and automated simulations separately.

Use Pass only for observed success, Fail for observed deviations, Untested for missing execution or evidence, and N/A only with a specific reason. For unavailable hardware, name the missing device and the verification still needed. Report counts by status, blockers, outstanding risks, fixes and retest results.

Present the report to the owner. Hold release preparation at this gate until critical failures are fixed, required evidence is available and the owner explicitly accepts the report for this build. Record the decision and any accepted noncritical risks. A changed artifact requires a refreshed report and approval. Approval does not authorize external distribution.
