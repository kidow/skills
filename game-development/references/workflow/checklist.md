# Development checklist

At setup, after scope changes and before handoff, refresh the project dashboard. Use the checklist to find omissions even in an empty project. Work can continue while checks are open. Resolve the current milestone's checks before declaring it complete. Run audit-project for a full review and release-check for the candidate.

## Select the inventory

Review [spatial audio relevance and evidence](../audio/spatial-audio-records.md) independently of the storefront or multiplayer scope. Resolve the A/B decision, in-game cues, output accessibility, applicable integration and fairness checks, and each target budget.

Record the [multiplayer scope](../multiplayer/records.md) separately from genre and service dependencies. Use the Multiplayer page to review applicable modes, real group feedback, platform and package evidence. The mp.* rows come from local multiplayer records. Do not override them in checklist.md.

Only adopted [Sketchfab assets](../assets/sketchfab.md) create required Sketchfab rows. Resolve model identity, acquisition, component rights, adaptation cost, runtime evidence and standard provenance together. A shortlist or a viewer preview cannot close an import check.

Record [genre priority and stage](genre-priorities.md) in discovery.json. Later is a calculated display status for unfinished formal design and showcase work. It reduces the current denominator only. It never waives a release or community prerequisite.

Use the [showcase registry](../design-system/showcase.md) for shared UI and effects. Reconcile registry coverage against actual game code and verify package exclusion on each candidate. Only a small game with no shared elements can skip with a documented reason.

Include the [Design System audit](../design-system/records.md). Resolve each applicable rule in game or document why a whole domain is absent. The generated design.* checks come from design-system.json and cannot be closed by editing checklist.md.

Use [early development checks](priority-selection.md#dashboard-record) to separate current priorities from the full inventory. Confirm the promise and comparison, resolve current risks, then verify direct prototype play, target-quality slice and production forecast as those phases become relevant. Blocked checks stay open. Later ideas stay visible without increasing current totals. Existing release, rights, approval and genre checks remain in force. Never use a deferral to clear a required check.

Use [design experiments](../principles/index.md) only where a real decision benefits from one. Proposals appear on the dashboard alone. Each committed experiment adds one principle.ID check. Verify the observation, evidence, decision and reason, including when the idea was dropped. Reopen an affected experiment after a change. Track implementation and regression checks separately.

For each new game or asset family, record the [relevant catalogs and fresh search](../assets/sourcing.md) with the existing asset-origin audit prompt. Original work is valid. Exclude comparison candidates from totals. For every adopted provider check commercial use, modification, redistribution, public repository permissions, approvals, style and placement. Verify [private restoration and shipped credits](../assets/distribution.md) as applicable. Reconcile the draft against the build before release. Resolve missing imports or record retirement before removing them. Recheck after changes.

Maintain the [scope and delivery checks](delivery.md) alongside these rows. Confirm the scope from project decisions before excluding work. If the file is missing, the dashboard shows an unresolved scope check. It expands after setup. Resolve mandatory core prompts through actual decisions and tests. Audience, playable scope, loop, rules, launch journey, controls, build, state ownership, test coverage and target package checks require evidence in every full audit.

The [Discord checklist](../../scripts/usage.md#discord-community) is separate from the game denominator and release checks. Only after the game and asset checks pass can the owner authorize private setup. Never exclude an unfinished game feature to unlock Discord. Existing in-game social features still require their own audit.

Include [playable quality](../../scripts/usage.md#playable-builds-and-quality) across genres. On ordinary changes record the short result and reopen affected items. Preserve video or sequential captures at milestones and for failures. The full audit expects the current build's evidence. Do not require every narrow change to repeat the entire milestone review.

Also review the independent [title screen checks](../screens/title/validation.md) for every genre. Use the [dashboard record format](../../scripts/usage.md#title-screen). Direct play excludes presentation only with an owner decision and a reason. Keep research, first launch and return mandatory.

1. Keep every prompt from [the shared audit](audit.md) in docs/game/audit.md. Preserve its wording and update the status and evidence fields in place. A missing row stays red. Restore missing rows from the current template without overwriting prior decisions.
2. Review [story](../narrative/index.md) separately, including for games without dialogue. Keep six decisions visible. A whole-story exclusion covers children without their own records. Reconcile any existing child decisions first.
3. Set a single `- Genre: puzzle, horror` line in docs/game/progress.md using the applicable [guide filenames](../genres/) without extensions. Map the owner's terminology to those IDs. Ask one question if the loop is unclear. Include only mechanics actually used. For an uncovered loop, agree on its decisions and use [custom](delivery.md#scope) alongside applicable guides.
4. Review each selected guide's prototype, design and verification tasks, or design and verification for short guides. Identical prompts appear once. For overlapping tests, run once and cite the same evidence against each distinct requirement. When changing genres revisit prior results and exclusions before reusing them.

## Record decisions

For story and genre rows use docs/game/checklist.md. Create it on first update in older projects. Copy the ID shown in the dashboard. Use one bullet per ID and no pipes inside fields.

    - story | N/A | The approved brief specifies abstract tile puzzles with no fictional setting or cast.
    - puzzle.design | In progress | Two valid solutions accepted. Random boards still need a solver.
    - puzzle.verification | Verified | file:tests/results/puzzle.txt

Use the parent ID story only for exclusion. For individual decisions use story.world, story.characters, story.plot, story.dialogue, story.choices and story.endings.

- Red Missing includes absent, Open, unknown and unsupported completion or exclusion claims.
- Orange Planned requires a next step. Yellow In progress describes partial work. Blue Needs verification covers untested or changed work.
- Green Verified requires an observed result with a test or review reference. For planning decisions cite the reviewed brief and decision. A file's presence alone never proves quality.
- Gray N/A requires a concrete reason tied to the approved scope. Record clear cases directly. Ask the owner one question at a time for uncertainty or changes to core scope. Never exclude unfinished work to improve totals. Exclusions remain visible outside the denominator.

On each change reopen affected checks, including dependent tests and invalid exclusions. For automatic stale detection append ` @sha256:HEX:relative/path` to a Verified note per relevant source or proof, using the digest command on each file. Use small stable inputs, never the generated dashboard or checklist itself. Missing or changed tracked sources turn blue on refresh. Review untracked changes manually. Keep the evidence and reason meaningful even without automation. Run dashboard after updating the records.
