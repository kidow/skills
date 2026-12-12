---
name: game-development
description: Start a game from scratch in an empty folder, even without an idea or engine. Plan, prototype, implement, balance, playtest, and review games across engines and platforms. Use for game design documents, gameplay features, production checklists, missing requirements, and release readiness. 빈 폴더에서 첫 게임 시작, 게임 기획, 게임 제작, 밸런싱, 플레이테스트, 출시 전 누락 점검에 사용한다.
---

# Game Development

Keep track of what the player experiences, what the team has built, and what still needs proof. Respond in the user's language.

## Start

Inspect the target directory, including hidden project markers and nested projects. Preserve existing work. Ask which project to use if ambiguous. Reuse decisions from the user's request, notes, scenes, configuration, and tests.

- Empty folder or notes only: if the premise is missing, read brainstorming first. If an idea exists, summarize the action, obstacle, feedback, stopping point, and one open question. Ask only for blocking choices, including device or engine when needed. Wait unless the user delegated those choices.
- For planning, use game-design-document and stop at a brief and experiment plan. For a requested first build, use prototyping and the relevant platform. If the engine is delegated, explain the choice briefly.
- Existing game: identify the milestone and affected behavior. trace the change through rules, presentation, persistence, and tests. Preserve unrelated behavior. Run relevant checks and exercise the changed path when possible.

## Select references

Read only the linked files needed for the current decision. Use the descriptions below as the initial coverage check. Reassess when the task changes. Do not preload a directory.

- Combine genres by active mechanics. Use systems for shared rules. A genre alone never implies a shop, network play, or progression.
- Example: for offline gains in a browser idle RPG, start with idle and economy. Add web for tab suspension, RPG only if character builds affect production.
- If no genre fits, start with core-loop and select by behavior. Use multiple platforms only for actual targets.
- For a full audit or release review, open audit and account for all 32 items across eight sections. For a focused review, inspect only affected topics. Update an existing checklist when requested, otherwise report in chat.

Track each applicable item with its status, evidence or acceptance test, and next action. Use **Open**, **Designed**, **Built**, **Verified**, **Deferred** (name the milestone), or **N/A** (give the reason). Identify unknowns explicitly. A design can be verified against a brief while gameplay remains untested.

Use only the references relevant to the current checklist item. The checks below are suggested exercises. Use the linked material as guidance without requiring another skill, installing tools, or importing assets. Verify usage rights and attribution for any selected asset before shipping. Use these examples to design tests against the current game's rules. Check the linked revision before relying on implementation details.

## Reference directory

### workflow

- [brainstorming](references/workflow/brainstorming.md) — No premise or uncertain player fantasy
- [game-design-document](references/workflow/game-design-document.md) — Scope, rules, or a design document
- [prototyping](references/workflow/prototyping.md) — First playable build or risky mechanic
- [playtesting](references/workflow/playtesting.md) — Player observation and iteration

### genres

- [action](references/genres/action.md) — Real-time movement and reactions
- [rpg](references/genres/rpg.md) — Character builds and role choices
- [puzzle](references/genres/puzzle.md) — Constraint solving and level solvability
- [idle](references/genres/idle.md) — Automation and offline progress
- [roguelike](references/genres/roguelike.md) — Procedural runs and reset boundaries
- [simulation](references/genres/simulation.md) — Interacting models and time steps
- [strategy](references/genres/strategy.md) — Planning, trade-offs, and counterplay
- [rhythm](references/genres/rhythm.md) — Beat synchronization and timing judgments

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
- [audio](references/production/audio.md) — Sound cues and music transitions
- [ui-ux](references/production/ui-ux.md) — Navigation, controls, and accessibility
- [optimization](references/production/optimization.md) — Frame time, memory, and runtime behavior

### platforms

- [web](references/platforms/web.md) — Browser delivery
- [mobile](references/platforms/mobile.md) — Touch and mobile lifecycle
- [desktop](references/platforms/desktop.md) — Desktop windows and peripherals

### workflow

- [audit](references/workflow/audit.md) — Full audit or release readiness

## Finish

Finish with what was checked, what remains unverified, and the next highest-impact action. Never infer fun from a passing build or claim a playtest without observation.
