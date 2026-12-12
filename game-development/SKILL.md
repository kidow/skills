---
name: game-development
description: Start a game from scratch in an empty folder, even without an idea or engine. Plan, prototype, implement, balance, playtest, and review games across engines and platforms. Use for game design documents, gameplay features, production checklists, missing requirements, story and level design, packaging, publishing, live operations, and release readiness.
---

# Game Development

Keep track of what the player experiences, what the team has built, and what still needs proof. Respond in the user's language. Match local genre terms to the English guides by gameplay mechanics. Ask for clarification only when ambiguity changes the work.

## Start

Inspect the target directory, including hidden project markers and nested projects. Preserve existing work. Ask which project to use if ambiguous. Reuse decisions from the user's request, notes, scenes, configuration, and tests.

- Empty folder or notes only: if the premise is missing, read brainstorming first. If an idea exists, summarize the action, obstacle, feedback, stopping point, and one open question. Ask only for blocking choices, including device or engine when needed. Wait unless the user delegated those choices.
- For planning, use game-design-document and stop at a brief and experiment plan. For a requested first build, use prototyping and the relevant platform. If the engine is delegated, explain the choice briefly.
- Existing game: identify the milestone and affected behavior. Trace the change through rules, presentation, persistence, and tests. Preserve unrelated behavior. Run relevant checks and exercise the changed path when possible.

## Manage the work

For a new game, milestone change, resumed development or launch, use [lifecycle](references/workflow/lifecycle.md). Determine scope from the requested outcome. Keep one-off fixes focused. Stop at the requested deliverable, including when it is a plan or prototype.

For ongoing implementation, inspect existing design, issue tracker and progress records first. Use [project records](references/templates/records.md) in docs/game/ when no equivalent exists. Update evidence and the next step at handoff. Avoid generating a document suite for an experiment.

Ask before proceeding when a missing choice affects the premise, target, engine, art direction, monetization, large scope change, expense or public release. Reuse explicit decisions and delegated choices. Keep accounts, credentials, legal attestations and external publication under the owner's control. Never publish merely because a local check passed.

If agency depends on knowledge or story order, route to narrative. If position, traversal or sightlines matter, route to levels. Surface these dependencies even when unnamed. Cross-check story and map changes together when they affect progression.

## Task routes

- [Discovery](references/discovery/market.md) and [experience design](references/design/experience.md) for positioning, motivation, pacing, onboarding and learning.
- [Narrative](references/narrative/index.md), [levels](references/levels/index.md), [characters](references/characters/actors.md) and [content](references/content/catalog.md) for authored experiences. Follow only the relevant topic links.
- [Engine selection](references/engines/index.md), [architecture](references/engineering/architecture.md), [saving](references/engineering/saves.md), [math](references/mathematics/models.md), [AI](references/ai/behavior.md) and [services](references/backend/services.md) for implementation.
- [Asset pipeline](references/production/pipeline.md) for source-to-runtime workflows and presentation. [Business model](references/monetization/model.md) for pricing and entitlements.
- [Quality](references/quality/release.md), [rights and disclosures](references/compliance/review.md), [marketing](references/marketing/store.md) and [publishing](references/publishing/index.md) for distribution. Consult the selected channel early for external lead times and again before submission.
- [Measurement](references/analytics/events.md) and [operations](references/live-ops/operations.md) for improvements and incidents.
- [Optional local tools](scripts/usage.md) for scaffolding, status, audits, economy experiments, asset checks and release evidence. All workflows also work manually. Use installed specialist skills when helpful and authorized, for example visualstorming for concepts or image-style for art direction. Do not require them.
## Select references

Read only the linked files needed for the current decision. Use the descriptions below as the initial coverage check. Reassess when the task changes. Do not preload a directory.

- Combine genres by active mechanics. Use systems for shared rules. A genre alone never implies a shop, network play, or progression.
- Example: for offline gains in a browser idle RPG, start with idle and economy. Add web for tab suspension, RPG only if character builds affect production.
- If no genre fits, start with core-loop and select by behavior. Use multiple platforms only for actual targets.
- For a full audit or release review, open audit and account for all 32 items across eight sections. For a focused review, inspect only affected topics. For read-only audits report findings in chat.

Track each applicable item with its status, evidence or acceptance test, and next action. Use **Open**, **Designed**, **Built**, **Verified**, **Deferred** (name the milestone), or **N/A** (give the reason). Identify unknowns explicitly. A design can be verified against a brief while gameplay remains untested.

Use only the references relevant to the current checklist item. The checks below are suggested exercises. Use the linked material as guidance without requiring another skill, installing tools, or importing assets. Verify usage rights and attribution for any selected asset before shipping. Use these examples to design tests against the current game's rules. Check the linked revision before relying on implementation details.

## Reference directory

### workflow

- [brainstorming](references/workflow/brainstorming.md) — No premise or uncertain player fantasy
- [game-design-document](references/workflow/game-design-document.md) — Scope, rules, or a design document
- [prototyping](references/workflow/prototyping.md) — First playable build or risky mechanic
- [playtesting](references/workflow/playtesting.md) — Player observation and iteration
- [audit](references/workflow/audit.md) — Full audit or release readiness

### genres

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
- [Horror](references/genres/horror.md) — Tension and release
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
- [balancing](references/systems/balancing.md) — Tuning difficulty or comparing strategies
- [multiplayer](references/systems/multiplayer.md) — Shared state and network sessions
- [monetization](references/systems/monetization.md) — Purchases and ads

### production

- [game-feel](references/production/game-feel.md) — Input response and sensory feedback
- [art](references/production/art.md) — Visual direction, sprites, and models
- [Audio production](references/production/audio.md) — Plan cues, choose local music and effects tools, prepare loops and verify the in-game mix
- [Sound generation](references/audio/sound-generation.md) — Choose a local audio language model, diffusion model or video-to-Foley workflow for game effects and ambience
- [ui-ux](references/production/ui-ux.md) — Navigation, controls, and accessibility
- [optimization](references/production/optimization.md) — Frame time, memory, and runtime behavior

### platforms

- [web](references/platforms/web.md) — Browser delivery
- [mobile](references/platforms/mobile.md) — Touch and mobile lifecycle
- [desktop](references/platforms/desktop.md) — Desktop windows and peripherals

## Finish

Report the milestone reached, build identity where applicable, evidence, untested risks, and next decision. Separate playable, packaged, submitted, approved and publicly available. Never infer fun from a passing build or claim an unobserved playtest.
