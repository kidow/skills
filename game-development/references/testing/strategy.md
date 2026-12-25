# Decide what to run and when

## Cadence

Use the [change-based test selector](../../scripts/usage.md#change-based-tests) or equivalent project commands. P0 protects basic playability. P1 adds broad regressions, including [encounter simulations](automated-play.md#combat-coverage) when relevant. Explicitly run the complete applicable set at major milestones. Classify by actual impact and raise the tier when path hints miss a dependency.

Use [change impact and temporary state](targeted.md) to narrow each change check. Generate the smallest starting state on demand. Keep the short runtime check and the full milestone cadence below.

Before implementation, identify the player-visible result, an observable failure, a neighboring path and the smallest repeatable fixture. Check the current baseline when available.

After each game change, run relevant automated checks and a short [playthrough](e2e.md) in the running game. Include the altered path, feedback and recovery. After a fix rerun the failed case and an adjacent path. For a project without runnable gameplay, verify what exists and leave the first playable check open.

At prototype, vertical slice, alpha, beta and release candidate milestones used by the project, exercise the entire in-scope flow and [regressions](regression.md). Include changed platforms, transitions, failure paths and previously fixed defects. Combine stages for a small game without dropping relevant checks. Follow [release verification](release.md) for exported builds.

## Execution choices

Inspect project versions, manifests, scripts and CI first. Prefer existing tools and verify availability before adding a dependency. Record the exact working command. A runner with zero discovered tests gives no passing evidence.

- [Unity](../engines/unity.md): use installed Test Framework Edit Mode tests for rules and Play Mode for scene behavior. Verify input and persistence again in a player build.
- [Godot](../engines/godot.md): use the project's headless script or installed test add-on for logic and scene fixtures. Launch a rendered build for focus and frame-dependent behavior.
- [Unreal](../engines/unreal.md): use existing Automation tests for rules and Functional Testing maps for level interactions. Repeat the route in the packaged game.
- Browser games: use the existing JS or TS runner for deterministic logic and a browser driver such as Playwright when available. Pair canvas input with rendered evidence and read-only state checks. Recheck the hosted origin and supported devices.

## Choose a genre-specific failure

Start with the selected genre guide. Combine risks for hybrids. Examples include an unreachable board after shuffle in a [puzzle](../genres/puzzle.md), loss of permanent unlocks after a [roguelike](../genres/roguelike.md) reset, drift after audio resume in [rhythm](../genres/rhythm.md), missed checkpoint order in [racing](../genres/racing.md), and frame-dependent invulnerability in [action](../genres/action.md). For [incremental](../genres/incremental.md) growth compare offline and online accrual at cap boundaries. For any other genre derive one invariant, one failure route and one recovery action from its core loop.

## Record and recover

Append a brief result per change to existing QA or progress records. Include revision, target, command or route, expected and observed behavior, status and any gap. Example: “r42 · browser · pause → settings → back · expected paused, observed resumed · Fail · issue 18.” Keep separate rows when environments or outcomes differ.

For failures and milestones retain the minimal replay data, device details and relevant comparison evidence such as traces, paired captures or timing summaries. Use the existing issue and release records. Remove secrets and personal data. Preserve required art review evidence separately.

Use Pass, Fail, Untested and N/A as defined in [release QA](../quality/release.md). When a runtime or device is unavailable, perform useful substitutes and label their limits. Leave the original check Untested. Continue independent work and ask for the smallest remaining verification before closing that milestone. Never report a simulated session as observed play.
