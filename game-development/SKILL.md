---
name: game-development
description: Start a game from scratch in an empty folder, even without an idea or engine. Plan, prototype, implement, balance, playtest, and review games across engines and platforms. Use for game design documents, gameplay features, production checklists, missing requirements, story and level design, packaging, publishing, live operations, and release readiness.
---

# Game Development

Keep track of what the player experiences, what the team has built, and what still needs proof. Respond in the user's language. Match local genre terms to the English guides by gameplay mechanics. Ask for clarification only when ambiguity changes the work.

## Ten questions for every game

Revisit these questions when making and testing the game. Use [Playtests](references/mechanics/playtests.md) to connect each answer to a scene, observed behavior and a decision. Ask the owner about consequential uncertainties one at a time. Keep the existing direct play approval.

1. **Core appeal** — Would the central action still be enjoyable without the surrounding rewards?
2. **Discovery** — Can a new player discover what to do without help from the developer?
3. **Control** — Does the game respond as the player intended and expected?
4. **Choice** — Do changing circumstances give the player reasons to choose differently?
5. **Failure** — After a setback, can the player explain what happened and what to try next?
6. **Mastery** — What can the player understand or do better through play, beyond character upgrades?
7. **Curiosity** — What makes the player wonder what might happen next?
8. **Repetition** — Does repeating the loop reveal new pleasures or turn into a chore?
9. **Memory** — Which feeling or moment stays with the player after they stop?
10. **Volition** — When free to stop, does the player choose to continue or return?

## Start

For security checks, automatically run applicable reviewed local tools during development and candidate verification. Ask one question at a time only before a new installation, sending project information externally or incurring costs. Follow the [local execution procedure](references/security/testing/automated-checks.md#automatic-local-execution).

Assess [game security](references/security/index.md) from the first playable scope. Maintain the [Security page and checklist](scripts/usage.md#security). Run affected checks after each change and repeat the entire applicable review against each release package. Block missing evidence and material risks. Document the rationale and follow-up for low residual risks.

Use [genre priorities](references/workflow/genre-priorities.md) to decide whether systems, presentation or both lead. Record one critical test and scale the design system by stage.

For a new game use [game discovery](references/workflow/game-discovery.md). Start with the player experience and one assumption whose failure would change direction. Recommend the [smallest next test](references/workflow/priority-selection.md) and explain why it comes first, what to observe and what can wait. Rank routine tasks yourself. Ask one consequential question at a time before changing direction or scope.

Inspect the target directory, including hidden project markers and nested projects. Preserve existing work. Ask which project to use if ambiguous. Reuse decisions from the user's request, notes, scenes, configuration, and tests.

- Empty folder or notes only: use the [adaptive interview](references/workflow/brainstorming.md). Ask one relevant question per turn with concrete choices, a reasoned recommendation and room for a custom answer. Wait for the response, then adapt the next question. Skip resolved, delegated and irrelevant decisions. Stop once the core brief and next experiment are clear.
- For planning, use game-design-document and stop at a brief and experiment plan. For a requested first build, use prototyping and the relevant platform. If the engine is delegated, explain the choice briefly.
- For a new game, confirm the core brief before implementation. Reuse decisions already supplied or delegated. Run automated checks first, then give the owner a playable prototype and wait for their firsthand [playtest feedback](references/workflow/playtesting.md). Apply feedback and retest before expanding detailed design under the [lifecycle](references/workflow/lifecycle.md).
- Existing game: identify the milestone and affected behavior. Trace the change through rules, presentation, persistence, and tests. Preserve unrelated behavior. Run relevant checks and exercise the changed path when possible.

## Manage the work

Use the [project agent setup](references/workflow/agent-setup.md) when starting a game or coordinating sessions. Keep durable rules in one place, separate manual edits from generated work, and verify handoffs independently. For changes, select [test tiers](scripts/usage.md#change-based-tests) and add player-input simulations where relevant. Reserve bounded review loops for ambiguous creative work.

After each game change, run relevant automated checks and a short playthrough in the running game. At major milestones run the full in-scope journey and regression tests. Use the [testing routes](references/testing/index.md) to select checks and [test strategy](references/testing/strategy.md) for evidence and missing environments. Keep required unverified checks open while continuing independent work.

For decisions not covered by an existing agreement or a specific approval rule, use the following boundary throughout development:

- If the choice changes the game's direction or what players see, hear, control or experience, explain the trade-off, recommend an option and ask one question. Wait for the owner's answer before changing the affected behavior.
- Make routine technical decisions independently within the agreed design. Examples include organizing modules, adding regression tests and optimizing a scene without changing its appearance or timing. Verify that player-facing behavior is preserved. If a technical constraint requires a visible compromise, bring that decision back to the owner.
- Keep all explicit review and approval steps in force, including feature acceptance. Reuse recorded decisions and avoid asking again unless the scope or relevant constraints change.

When a game needs persistent progress, ask the owner to choose the [save strategy](references/engineering/saves.md) for that game before implementing it. Reuse an explicit project decision. Do not assume local, cloud or hybrid storage by default.

Start new games in one language. Use the agreed language or ask if unclear. Defer translation keys, locale catalogs, language selectors and multilingual testing until another language is requested or required. Preserve existing localization in ongoing projects. For single-language audits, check readability, fonts and formatting in the supported language only. Treat storefront language requirements separately.

Triage [bugs](references/quality/release.md) as soon as they surface. Interrupt feature work for critical defects, fix and verify them first. Record other issues and prioritize by impact, frequency and available workarounds. Disclose outstanding issues at feature review.

After implementing each feature, run basic checks, show the owner the working result and wait for [feature feedback](references/workflow/lifecycle.md) before starting the next feature. Apply the feedback and retest. Treat a feature as one independently reviewable behavior, not each file, asset or implementation step.

In a Git-managed game project, automatically commit each accepted feature locally after the relevant tests pass on the accepted version. Include only that feature's changes. Push only on explicit request.

Confirm the initial release scope and exclusions with the owner. Record additional ideas in the [backlog](references/templates/records.md) without expanding the release. Assess player need, effort and schedule impact before proposing changes. Only move an idea into committed work once the owner explicitly includes it. Reuse decisions already made.

Automatically run [focused reference research](references/discovery/market.md) when planning a game and before designing or substantially revising a major system. Use comparable games, developer articles and relevant GitHub projects to inform the decision. Preserve the approved direction. Report sources, what changed and how to test it. Reuse current findings for routine implementation.

Before changing an existing game, compare the request with approved worldbuilding, character knowledge, gameplay rules and presentation standards. If they conflict, cite the specific decision, explain the player-facing consequence and recommend an alternative that preserves the requested function. Ask one question about whether to use the alternative, revise the rule or keep the current design. Wait before changing affected work. Do not silently reinterpret the request or rewrite the baseline. If the owner has already explicitly resolved this conflict, apply that decision and [record its scope](references/templates/records.md).

For a new game, milestone change, resumed development or launch, use [lifecycle](references/workflow/lifecycle.md). Determine scope from the requested outcome. Keep one-off fixes focused. Stop at the requested deliverable, including when it is a plan or prototype.

For ongoing implementation, inspect existing design, issue tracker and progress records first. Use [project records](references/templates/records.md) in docs/game/ when no equivalent exists. Update evidence and the next step at handoff. Avoid generating a document suite for an experiment.

At development start run [init-project --write](scripts/usage.md) from the game root. Maintain the offline dashboard, root dashboard.html shortcut and shared ~/.game-development/index.html. Register only games worked on with this skill. Respect --local-only and existing exclusions. For “open this game's dashboard” refresh with dashboard --open. For “show my games” use projects --open. In read-only reviews link existing files without writing.

For any visual creation, import, change or review, including one small icon, use [visual consistency](references/production/consistency.md) before making production assets. When choosing a new game's art direction, show four actual style samples of the same scene in a 2×2 comparison and ask the owner to choose. Obtain the owner's approval of a representative scene and one reference per asset family before expanding production. Reuse the approved baseline across sessions. Ask again only for a change to that baseline or an ambiguous judgment. Check every asset against its own reference and its surroundings.

Ask before proceeding when a missing choice affects the premise, target, engine, art direction, monetization, large scope change, expense or public release. Reuse explicit decisions and delegated choices. Keep accounts, credentials, legal attestations and external publication under the owner's control. Never publish merely because a local check passed.

Prefer suitable free and open-source tools. Before incurring any cost, present a [cost comparison](references/templates/records.md) with a free alternative when available. Separate one-time, recurring and usage-based charges. Wait for explicit approval of the proposed expense. A project budget alone does not authorize spending.

If agency depends on knowledge or story order, route to narrative. If position, traversal or sightlines matter, route to levels. Surface these dependencies even when unnamed. Cross-check story and map changes together when they affect progression.

## Task routes

- [Multiplayer](references/multiplayer/index.md) — Determine solo, couch, online or hybrid play independently of genre. Combine only active modes. Build one shared choice early and confirm with real people before accepting the core experience. Prefer Steamworks coverage to new recurring costs on Steam. Maintain the [Multiplayer page and checks](references/multiplayer/records.md).

- [Component showcase](references/design-system/showcase.md) — Build a development-only gallery from real shared UI and effects. Register scene or route links, verify parity and test exclusion from the release package.

- [Game design system](references/design-system/index.md) — Start with temporary rules. Consolidate approved art, UI, type and feedback, then compare actual play against the same standards in Design System and the checklist.
- [Shared game icons](references/assets/game-icons.md) — Compare Game-icons.net symbols, approve representative artwork and the credit method once per family, and reuse that decision within scope. Check actual sizes, non-color states and shipped credits.

- Test [one promising prototype](references/workflow/prototype-experiments.md) first. Compare two or three only when the core appeal is uncertain or credible directions compete. Before full production verify a [target-quality slice](references/workflow/vertical-slice.md). [Estimate production](references/workflow/production-readiness.md) from two comparable completed units for repeated content or the first finished path for a small game. Keep the dashboard priority synchronized with the current milestone.

- When shaping the loop, reviewing play, cutting scope or planning updates, select only [developer principles](references/principles/index.md) that illuminate a current decision. Lead with what this game could try, name the speaker or studio and game, and explain what would change the recommendation. Ask one question at a time for changes of direction. Keep proposals outside checklist totals until committed.

- For every new game and asset family, select the [relevant catalogs](references/assets/sourcing.md) and search current sources, including [OpenGameArt](references/assets/opengameart.md) and [GameDev Market](references/assets/gamedev-market.md) where relevant. Compare public listings first. Download GameDev Market assets only after owner approval. Separate shortlisted options from imports. Verify [rights](references/assets/license-review.md), [style in play](references/assets/style-integration.md) and [distribution and credits](references/assets/distribution.md). Prefer redistributable alternatives. Restricted originals require explicit approval and private storage.

- At setup and scope changes, record [applicable checks and evidence](references/workflow/delivery.md) for the selected targets. Reuse unaffected development evidence. For each new candidate repeat core routes, physical device and package tests, then obtain fresh owner approval of the exact report.
- Follow [mechanics](references/mechanics/index.md) for combat, inventory, world rules and gameplay AI. [Check actual exports](references/content/integration.md) for structured content. For a small code-only game record the reason and an observed alternative test.
- During existing direct play reviews, [ask about fun, confusion and retry](references/mechanics/playtest.md) together. Require [paired simulation](references/mechanics/balance-lab.md) when economy, progression or chance drives the game.
- Use [delivery guides](references/delivery/index.md) from first export through updates. Public games need a promotion and support plan. Online services also need tested operations and shutdown plans. Keep expenses and external actions separately authorized.

When another language enters scope or existing localized content changes, use [game localization](references/localization/index.md). Supply reachable scene context, reopen affected translations when meaning changes even with identical wording, and report AI review, human review and runtime evidence separately.

During planning for every game, [compare record and ranking options](references/systems/leaderboards.md) before committing scope. Ask one consequential unresolved question at a time. For included features use the [catalog](references/templates/leaderboard-catalog.md) and [record UI](references/screens/leaderboards.md). Load [online delivery](references/platforms/leaderboards.md), [competitive ratings](references/systems/competitive-ranking.md) and [season operations](references/live-ops/ranking-seasons.md) only when relevant.

During planning for every game, [evaluate achievements](references/systems/achievements.md) against comparable games and target platforms before fixing scope. Present the recommendation and evidence. Ask only consequential unresolved decisions, one at a time. If included, use the [catalog](references/templates/achievement-catalog.md), [player UI](references/screens/achievements.md) and [platform integration](references/platforms/achievements.md) as needed.

For Escape, in-game menus, interruptions or resume behavior, use the [pause menu guide](references/screens/pause.md). Research comparable games first and reuse approved UI and typography.

For new games, [research comparable games](references/screens/research.md) before proposing the [screen inventory](references/screens/index.md) and [settings](references/settings/index.md). Show the evidence and scope during planning. Handle routine choices directly and ask one unresolved owner decision at a time. Preserve existing approval gates. For targeted changes load only affected routes.

- [Game versioning](references/workflow/versioning.md) — Maintain the game version and changelog automatically as accepted features and fixes land. Preserve existing project conventions.

- [Development debugging](references/engineering/debugging.md) — Build a basic debug environment with the first playable version of every game. Add controls for active mechanics automatically. Keep the management dashboard, ordinary play and debug sessions distinct. Verify that development tools are absent from the shipping artifact.
- [Optional Discord community](references/community/index.md) — Keep Discord separate from release. No setup until all applicable dashboard items are implemented, verified and reviewed, followed by explicit owner approval of the private plan. Check [individual permissions](scripts/usage.md#discord-community) again for invites, public launch, posting and integrations. Use offline status and aggregate counts by default.

For a new game, outline the [whole roadmap](references/templates/records.md) through the requested endpoint first. Break only the current stage into actionable tasks. Show the roadmap and active tasks separately on the dashboard. At each transition, record the outcome, revisit dependencies and scope, then detail the next stage.

Use the same neutral dashboard layout and fixed light palette across projects. Keep game-specific art in previews. Do not add theme controls or switch styles with system appearance.

- Keep the dashboard asset gallery current with reference comparisons, image and animation previews, playable music and effects, and per-item review status. Include rendered proof for engine-only assets.
- Maintain the offline [Asset Library](scripts/usage.md#asset-library) alongside the gallery. Index existing reviewed assets and enrich them from real animation, model and audio data. Only add missing deliverables to the checklist when explicitly designated by the owner. Never infer a backlog from the brief.
- For every new game include [input research](references/input/research.md) in comparable-game analysis. Maintain [dashboard support panels](scripts/usage.md#player-support) from actual defaults, [PC coverage](references/quality/pc-compatibility.md) where relevant, data locations, [player instructions](references/publishing/player-guide.md) and [known issues](references/live-ops/troubleshooting.md). Never read personal bindings for the dashboard. Recheck [device behavior](references/input/testing.md) when controls change.

- Maintain the dashboard's local document library alongside progress. Organize all game development Markdown under docs/game/ by topic. For existing documents elsewhere, register their project-relative paths in docs/game/library.json as described in the [dashboard guide](scripts/usage.md). Keep the original documents authoritative.

- [Naming and branding](references/marketing/store.md) — Propose ten game titles, wait for the owner's selection, then present four original logo mockups for that title. Reuse approved decisions.
- [Launch materials](references/marketing/store.md) — Create promotional assets from actual gameplay and approved designs. Obtain owner approval for each item. Request separate authorization before external upload or publication.
- [Highlights](references/marketing/viral-moments.md) — Review shareable moments in every game. Log reproduction steps first. Propose a scene, length and framing for the main channel. Public releases require one owner-approved gameplay introduction. Compare changed builds, reapprove changed cuts or claims and refresh the [offline page](scripts/usage.md#highlights). Automatic capture needs a separate decision.

- Before release, run the [full candidate test plan](references/quality/release.md) and [verify the report against the package](references/workflow/delivery.md#release-candidate). Keep approval of test results separate from permission to upload or publish.

- [Story direction and chapters](references/narrative/index.md) — For story-driven games, offer four world and main plot directions when the premise is open. Let the owner select one, then obtain approval for each chapter individually before implementing it.

- [Map and stage approval](references/levels/index.md) — Obtain individual approval for every hand-authored layout. For [procedural maps](references/levels/generation.md), obtain approval of the rules and four representative seed previews together, then validate subsequent outputs automatically.
- [Map editor selection](references/levels/editor-selection.md) — Start with [LDtk](references/levels/ldtk/index.md) for connected rooms and gameplay grids, [Tiled](references/levels/tiled/index.md) for complex tile layouts, or native tools for engine-driven spaces. Test one representative map first. Compare alternatives hands-on only if import or iteration remains uncertain. Keep one editable source. Review all spatial games in Maps, including 3D, or record why spatial play is irrelevant.

- [Game UI](references/ui/index.md) — Research gameplay tasks and select relevant HUD, component, genre and platform guides. After art approval, [compare four layouts](references/production/screens.md) on the same scene and wait for the owner's choice before font selection.
- [Game UI Database and screen inspection](references/ui/game-ui-database.md) — Record task-matched links, timestamps and decisions in UI References. Inspect real captures of the core journey and shared components in UI Inspector. Recheck changed or risky states.
- [Title screens](references/screens/title/index.md) — Research launch routes. Obtain owner selection from four dedicated concepts and a separate working-build approval. Direct entry requires explicit approval and rationale. Maintain the dashboard title panel and always test first launch and return.
- [Typography](references/typography/index.md) — For every new game, consult the [font catalog](references/typography/catalog/index.md) and run a fresh web search for free and paid alternatives. Compare both sources before proposing four combinations on the chosen UI layout. Wait for approval before extending the interface. Confirm purchases separately. Use AI font generation only on request.

- [Graphics production](references/production/art-production.md) — For new art, prefer AI image generation or procedural generation. Use external assets only where needed after confirming usage rights and consistency with the approved style.
- [3D materials](references/3d-art/materials/index.md) — Evaluate Matsynth first for terrain and repeating backgrounds. Compare scans and authored work for close-ups or signature materials. Approve family samples with the existing art review, bake by default and track adopted surfaces in [Materials](scripts/usage.md#materials).
- [3D assets](references/3d-art/index.md) — Compare [Sketchfab](references/assets/sketchfab.md) candidates with direct creation on style, quality, rights and adaptation effort. Prefer Sculta blockouts and Blender finishing for rigid kits. Model organic forms directly in Blender from approved views. Use image-to-3D only on request. Separate comparison previews from engine-verified deliveries.
- [Character design](references/characters/actors.md) — Present four visual options per lead or key NPC for individual selection. Use the approved style for supporting characters without a separate design vote.

- [Library selection](references/engineering/architecture.md) — Check existing capabilities and evaluate proven open-source libraries before writing a custom solution. Implement directly when no candidate fits.
- [Godot assets and reusable systems](references/engines/godot.md) — Find relevant [official demos](references/engines/godot-demo-workflow.md). Compare screen checks with engine trials, inspect the source and replay the interaction before adapting it. Compare direct work with isolated, version-matched imports. Ask before architecture or save changes. For adopted files record notices, actual game input, visible feedback and boundary results in the Asset Library.

For every game, including a small prototype, manage the [consistency record](references/production/consistency.md) across sessions. Present one initial approval set covering only relevant visual, audio, character voice and interface writing samples. Track files, rule changes and review evidence with [review tools](scripts/usage.md). Do not require the user to maintain the inventory.

- [Discovery](references/discovery/market.md) and [experience design](references/design/experience.md) for positioning, motivation, pacing, onboarding and learning.
- [Narrative](references/narrative/index.md), [levels](references/levels/index.md), [characters](references/characters/actors.md) and [content](references/content/catalog.md) for authored experiences. Follow only the relevant topic links.
- [Engine selection](references/engines/index.md), [architecture](references/engineering/architecture.md), [saving](references/engineering/saves.md), [math](references/mathematics/models.md), [AI](references/ai/behavior.md) and [services](references/backend/services.md) for implementation.
- [Game Programming Patterns](references/engineering/patterns/index.md) — Maintain [Architecture](scripts/usage.md#architecture) from real code and tests in every game. Show one core flow and one writer per mutable fact. Review only actual states, events, patterns and measured optimizations. Test internal changes and ask before affecting saves, multiplayer authority, core rules or costs.
- [Game algorithms and Red Blob Games](references/algorithms/index.md) — Register only algorithms that materially affect game rules, fairness or performance. If none qualify, record why in algorithms.json. Compare engine and custom options, capture real inputs and outcomes, then inspect them in Algorithms. Keep explanatory examples separate from verification.
- [Shaders and Shadertoy](references/shaders/index.md) — Use [The Book of Shaders and game recipes](references/shaders/book-of-shaders.md) for independent implementations. External code requires commercial clearance and owner approval. Track authored, modified or critical effects in Shader Lab with engine evidence. Compare runtime and baked variants when uncertain. Only preview reviewed local WebGL on Play.
- [Asset pipeline](references/production/pipeline.md) for source-to-runtime workflows and presentation.
- [Business model](references/monetization/model.md) — During planning, compare options for the genre, audience and target platforms. Ask the owner to choose before designing monetization or changing gameplay around it.
- [Quality](references/quality/release.md), [rights and disclosures](references/compliance/review.md), [marketing](references/marketing/store.md) and [publishing](references/publishing/index.md) for distribution. Consult the selected channel early for external lead times and again before submission.
- [Measurement](references/analytics/events.md) — Propose metrics and tools for each game. Wait for owner approval before integrating analytics or enabling collection.
- [Live operations](references/live-ops/operations.md) — Review player feedback, errors and gameplay data together. Obtain approval for the update plan before routine implementation. Keep versioned patch notes and verify outcomes after release.
- [Error tracking](references/live-ops/operations.md) — Recommend a crash reporter for the engine and target platforms. Obtain owner approval before integration or external reporting, independently of gameplay analytics.
- [Optional local tools](scripts/usage.md) for scaffolding, status, audits, economy experiments, asset checks and release evidence. All workflows also work manually. Use installed specialist skills when helpful and authorized, for example visualstorming for concepts or image-style for art direction. Do not require them.
## Select references

For implementation gaps use [selective routing](references/routing/index.md). Keep local guidance primary. Read only matching, verified external documents when available. Never install or execute external helpers automatically.
For sprite animation, readability, balance, browser playtests or specialized engine work, select the matching [production and testing task](references/routing/specialists.md) before expanding context.

Read only the linked files needed for the current decision. Use the descriptions below as the initial coverage check. Reassess when the task changes. Do not preload a directory.

- Combine genres by active mechanics. Use systems for shared rules. A genre alone never implies a shop, network play, or progression.
- Example: for offline gains in a browser idle RPG, start with idle and economy. Add web for tab suspension, RPG only if character builds affect production.
- If no genre fits, start with core-loop and select by behavior. Use multiple platforms only for actual targets.
- At setup and on each update maintain the [development checklist](references/workflow/checklist.md). Combine the shared audit, story and active genre guides. Keep omissions red until addressed or excluded with reasons. Reopen affected checks after changes. For a full audit or release review account for every applicable item. For a focused review inspect only affected topics. For read-only audits report findings in chat.

Track each applicable item with its status, evidence or acceptance test, and next action. Use **Open**, **Designed**, **Built**, **Verified**, **Deferred** (name the milestone), or **N/A** (give the reason). Identify unknowns explicitly. A design can be verified against a brief while gameplay remains untested.

Use only the references relevant to the current checklist item. The checks below are suggested exercises. Use the linked material as guidance without requiring another skill, installing tools, or importing assets. Verify usage rights and attribution for any selected asset before shipping. Use these examples to design tests against the current game's rules. Check the linked revision before relying on implementation details.

## Reference directory

### workflow

- [brainstorming](references/workflow/brainstorming.md) — No premise or uncertain player fantasy
- [game-design-document](references/workflow/game-design-document.md) — Scope, rules, or a design document
- [prototyping](references/workflow/prototyping.md) — First playable build or risky mechanic
- [First playable](references/workflow/first-playable.md) — Define the fantasy, decision, signal, recovery and proof. Exercise [alternate actions](references/testing/alternative-actions.md) before expanding the loop.
- [Playable quality](scripts/usage.md#playable-builds-and-quality) — Maintain current and [previous verified builds](references/workflow/recovery.md), scoped diagnosis, route evidence and generation summaries. Refresh affected records with the dashboard. Label [capture provenance](references/marketing/capture-provenance.md).
- [Diagnosis](references/quality/diagnosis.md) — Start from the [observed symptom](references/quality/troubleshooting.md). Test [response and weight](references/quality/game-feel.md) or [matched views](references/quality/camera-review.md) as relevant. Preserve behavior through [asset replacement](references/production/asset-replacement.md) and track [generation costs](references/production/generation-costs.md).
- [playtesting](references/workflow/playtesting.md) — Player observation and iteration
- [audit](references/workflow/audit.md) — Full audit or release readiness

### genres

- [Platformer](references/genres/platformer.md) — Measured traversal and landing
- [Tower defense](references/genres/tower-defense.md) — Routes, placements and waves
- [Visual novel](references/genres/visual-novel.md) — Branches, read history and rollback

Select the narrowest match for the current question. Read the shared genre guides only for cross-cutting decisions. Sources illustrate individual mechanics. Prototype sizes, tuning examples and tests are suggested exercises.

- [action](references/genres/action.md) — Real-time movement and reactions
- [rpg](references/genres/rpg.md) — Character builds and role choices
- [simulation](references/genres/simulation.md) — Interacting models and time steps
- [strategy](references/genres/strategy.md) — Planning, trade-offs, and counterplay

#### Role-playing and shared worlds

- [MMORPG](references/genres/mmorpg.md) — Shared worlds and persistence
- [Action RPG](references/genres/action-rpg.md) — Execution and character builds
- [Turn-based RPG](references/genres/turn-based-rpg.md) — Initiative and action costs
- [Collection RPG](references/genres/collection-rpg.md) — Roster building and team composition

#### Competitive play, exploration and runs

- [Team and competitive shooters](references/genres/team-shooter.md) — Rounds and cooperation
- [Extraction shooter](references/genres/extraction-shooter.md) — Returning safely and handling loss
- [Looter shooter](references/genres/looter-shooter.md) — Reward pools and equipment choices
- [AOS/MOBA](references/genres/moba.md) — Lane pressure and team objectives
- [Open-world action/adventure](references/genres/open-world.md) — Exploration and world state
- [Roguelike and roguelite](references/genres/roguelike.md) — Run variation and reset boundaries
- [Sports](references/genres/sports.md) — Rules and control assistance
- [Racing](references/genres/racing.md) — Handling and timekeeping
- [Horror](references/genres/horror.md) — Research the fear premise, select active subgenres and test tension, agency and recovery.
- [Survival](references/genres/survival.md) — Scarcity and risk
- [Sandbox and crafting](references/genres/sandbox-crafting.md) — Creation and combinations
- [Fighting](references/genres/fighting.md) — Frame timing and input resolution

#### Simulation, growth and session structure

- [Strategy simulation](references/genres/strategy-simulation.md) — Production and expansion
- [Management simulation](references/genres/management-simulation.md) — Bottlenecks and profitability
- [Casual](references/genres/casual.md) — Short sessions and retries
- [Idle](references/genres/idle.md) — Automation and returning to play
- [Incremental](references/genres/incremental.md) — Reinvestment and growth rates

#### Reasoning, music and tabletop

- [Puzzle](references/genres/puzzle.md) — Rule discovery and solvability
- [Deduction](references/genres/deduction.md) — Clues and hypotheses
- [Social deduction](references/genres/social-deduction.md) — Hidden roles and discussion
- [Rhythm and music](references/genres/rhythm.md) — Synchronization and chart design
- [Card games and TCGs](references/genres/card-tcg.md) — Zones and effect resolution
- [Board games](references/genres/board.md) — Legal moves and turn order
- [Casino games](references/genres/casino.md) — Probability and settlement

#### Mixed and unlisted genres

- Treat AOS as MOBA. For roguelites, add progression when unlocks persist. For deck-building runs, combine card-tcg and roguelike only when both rules matter.
- For shooters, select extraction-shooter for return and loss, looter-shooter for reward pools. For survival horror, select horror for tension, survival for depletion.
- For casual and idle games, use casual for session friction, idle for autonomous progress, incremental for reinvestment (even with no offline gains). For puzzles and mysteries, select puzzle for legal moves, deduction for clues, social-deduction for hidden roles.
- For tabletop games, use board for turn legality and casino only for chance-based settlement. For unlisted genres, ask what the player repeatedly decides, what changes, and what ends play. Start with core-loop and add only matching behavior.

### systems

- [core-loop](references/systems/core-loop.md) — Moment-to-moment choices and outcomes
- [progression](references/systems/progression.md) — Unlocks and learning curve
- [economy](references/systems/economy.md) — Resource sources, sinks, and rewards
- [Balancing](references/systems/balancing.md) — Model and simulate initial values, show the owner charts and predicted play outcomes, and obtain approval before adopting the baseline.
- [multiplayer](references/systems/multiplayer.md) — PvP, cooperative play, local seats, shared state and network sessions
- [monetization](references/systems/monetization.md) — Purchases and ads

### production

- [OpenFX](references/pixel-art/openfx.md) — Evaluate HUDs, panels and title screens first in OpenFX for new pixel games. Compare combat effects with PixelFX and original work. Keep text, live values, input and state in the engine. Require graphic rights and owner approval before adopting exports.
- [Pixel characters and animation](references/pixel-art/microsprite.md) — Create new layered Microsprite sources and sheets locally without MCP. Preserve existing pipelines. Verify timing, pose anchors and actual engine playback in Asset Library.
- [Pixel art](references/pixel-art/index.md) — Research [Lospec](references/pixel-art/lospec.md) and original options. Present each palette with its scene in the existing four art directions for one approval. Pin [roles and variants](references/pixel-art/palette-selection.md), check source pixels and verify the imported composite in motion at play size.

- [game-feel](references/production/game-feel.md) — Input response and sensory feedback
- [art](references/production/art.md) — Visual direction, sprites, and models
- [Audio production](references/production/audio.md) — When choosing a new score, present four playable 15–30 second samples for the owner to hear and select before producing the soundtrack. Reuse the selected direction for later cues.
- [Spatial audio](references/audio/steam-audio.md) — Across storefronts, compare engine audio and Steam Audio when direction, distance, barriers or room response affects play. Present matched sound and performance evidence for owner choice. Preserve critical cues and verify fallbacks per target in the [Spatial Audio dashboard](references/audio/spatial-audio-records.md).
- [Game sound design](references/audio/game-sfx.md) — Default to local Earshot and WAV masters for effects, UI, Foley, ambience and wordless reactions. For pixel art games with effects, [audition Earshot and Jsfxr](references/audio/jsfxr.md) on representative cues and let the owner choose by ear. Propose runtime synthesis separately only when it clearly improves on WAV playback. Record the tool and cue type in the [Asset Library](scripts/usage.md#sound-effect-comparisons). Verify triggers, mix and character fit in play.
- [Character and NPC dialogue](references/audio/character-voices.md) — Default to Mirli Soundbox for spoken lines, including single words. Let the owner choose coverage. Audition four voices per lead or minor role group, reuse approved profiles and maintain the Voices library. Obtain separate approval for additional dubbed languages.
- [ui-ux](references/production/ui-ux.md) — Navigation, controls, and accessibility
- [Game Accessibility Guidelines](references/accessibility/index.md) — Review six areas at discovery and the consolidated Basic checks for every game. Connect actual barriers, test evidence, support claims and feedback through the Accessibility page and release checklist.
  Register gameplay blockers first at any level. Ask the owner one decision at a time only for substantial effects on core rules, competitive fairness or cost.
- [Optimization](references/optimization/index.md) — Research target hardware and comparable games during planning. Obtain owner approval of minimum specs and core performance targets. Profile measured bottlenecks and verify regressions against matched builds.

### platforms

- [web](references/platforms/web.md) — Browser delivery
- [mobile](references/platforms/mobile.md) — Touch and mobile lifecycle
- [desktop](references/platforms/desktop.md) — Desktop windows and peripherals

## Finish

After each development work unit, including changes to code, assets, design, balance, reviews, tests or handoff, update progress.md and relevant source records. Run the [dashboard command](scripts/usage.md) from the game root even if tests or reviews are pending. It syncs configured asset reviews, refreshes the snapshot and updates the project list. Verify the changed item and stage, then link the local dashboard. Report refresh failures separately, keep independent work moving and retry after fixing the cause. Exclude generated dashboards from commits and shipping builds. Skip this step for ordinary questions and read-only tasks.

Report the milestone reached, build identity where applicable, evidence, untested risks, and next decision. Separate playable, packaged, submitted, approved and publicly available. Never infer fun from a passing build or claim an unobserved playtest.
