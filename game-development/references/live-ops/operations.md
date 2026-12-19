# Live operations

Build the [minimum support plan and incident drill](../delivery/live-ops.md) for public releases. Include [service retirement](../delivery/preservation.md) for online dependencies.

For an approved Discord community use [community operations](../community/operations.md) for moderation, support, feedback and localized drafts. Check [separate approvals](../community/index.md) before outreach or integration.

Keep [known issues and recovery steps](troubleshooting.md) synchronized with build evidence and player support.

## Select an error reporter

Confirm engine version, runtime, operating systems and build architecture. Compare local logs with a suitable reporter. Explain coverage, costs, data sent, retention, consent and symbol handling. Ask the owner to approve the tool and scope before adding an SDK, enabling remote collection or uploading symbols. Check existing defaults first.

- Web games: consider [Sentry](https://docs.sentry.io/platforms/javascript/). For Android and iOS consider [Firebase Crashlytics](https://firebase.google.com/docs/crashlytics).
- Unity 6.2 and later: consider built-in [Unity Diagnostics](https://docs.unity.com/en-us/cloud-diagnostics/migration) for crashes and exceptions. Check the target support matrix. Compare [Sentry for Unity](https://github.com/getsentry/sentry-unity) when consolidating reports across projects.
- Steam: choose by engine and target OS. Valve documents [Steam Error Reporting](https://partner.steamgames.com/doc/features/error_reporting?language=english) as nearing end of life and restricted to 32-bit Windows applications. Avoid it for new releases. For a Unity game on Steam start with the Unity options. Avoid duplicate crash handlers.

After approval, test a controlled exception and supported crash case in a private packaged build. Verify build ID, readable stack frames, redaction and deduplication. Keep symbols linked to each build and exclude sensitive logs and raw player identifiers.

## Plan an update

1. Identify the live build, platform, review period and comparison period. Use only authorized sources. Group duplicate feedback by player problem, inspect error reports and compare relevant gameplay metrics across similar cohorts. Record missing evidence and conflicting signals. Never infer prevalence from review counts alone.
2. Separate observations from hypotheses. For example, if players report a difficulty spike and completions drop, check whether crashes or a broken checkpoint explain the decline before tuning difficulty. Reproduce the issue where possible.
3. Rank fixes, balance changes, usability improvements and content ideas by impact, reach, confidence, effort and regression risk. For each proposed change state the evidence, smallest useful intervention, expected outcome, acceptance test and recovery plan. Keep deferred ideas in the backlog.
4. Present the proposed version, scope, dependencies, estimated effort and risks. Wait for the owner's approval before implementing routine updates. For critical incidents, apply [bug triage](../quality/release.md) immediately. Keep external actions subject to their own authorization.
5. Follow the existing feature review, consistency and release checks. Draft patch notes for each version with platform, date, player-visible changes, save compatibility, required actions and known issues. Separate shipped changes from planned work. Obtain permission before publishing the notes or deploying the build.
6. After rollout, compare the original problem and related regressions against the baseline. Record the observation window, actual results and remaining uncertainty. Recommend keeping, revising or reverting the change. Do not assume that monitoring continues between sessions unless explicitly scheduled.

## Rollout and recovery

Assign a release owner, backup, support route and decision time. Before rollout record baseline crashes, successful launches, save failures, service latency and purchase errors where relevant. Agree which deviations halt distribution and which trigger investigation. Use a limited audience first when available.

For an incident, capture build, first occurrence, affected cohort and reproduction. Pause expansion, disable the faulty feature when safe and protect affected saves. Check reader compatibility before reverting binaries. Prefer a forward fix when newer data cannot be read by older builds. Rehearse recovery on a copy.

Verify the original failure and neighboring paths on the patched artifact. Draft a factual update, record decisions and add a regression test. For scheduled events test timezone boundaries, expired clients, duplicate claims and recovery after downtime. Review feedback alongside measured outcomes before committing to another update.
