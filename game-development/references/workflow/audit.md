# Full audit or release readiness

### 1. Concept and scope

- [ ] Define the audience, fantasy, distinctive interaction, and experience to avoid.
- [ ] Set the smallest playable scope, exclusions, resource constraints, dependencies, and milestone exit criteria.
- [ ] Identify the riskiest assumption about fun and the cheapest playable experiment that could disprove it.

### 2. Rules and player agency

- [ ] Map action → cost or risk → state change → perceptible feedback → next decision.
- [ ] Specify goals, legal actions, timing, movement, camera, collisions, interactions, and invalid inputs as applicable.
- [ ] Resolve success, failure, ties, simultaneous events, unwinnable states, undo, retry, and quit. Define what resets and what persists.
- [ ] For opponents or simulations, define behavior, warning cues, counterplay, randomness, and reproducible scenarios.

### 3. Content, progression, and balance

- [ ] Sketch the first encounter, how the player practices, how challenges combine, and what mastery unlocks.
- [ ] Inventory levels, encounters, puzzles, items, characters, dialogue, and endings as applicable. Define authoring and validation steps for repeatable content.
- [ ] Record tunable values with units and expected ranges. Compare novice, typical, and expert paths for difficulty spikes, dominant strategies, and dead ends.
- [ ] Trace reward sources, spending, caps, unlocks, and recovery from depletion. Check pacing over one session and across returns.

### 4. Player journey and accessibility

- [ ] Reconcile the [screen inventory](../screens/index.md) and [settings records](../settings/index.md) against the current build on each target. Flag missing routes, inert controls, unverified recovery, unintended resets and stale exclusions. Link failures to reproduction steps and keep blocked checks open.

- [ ] Walk through launch, first meaningful action, instruction, play, pause, settings, results, restart, resume, and exit. Include loading, empty, and error states.
- [ ] Where an in-game menu exists, [verify pause and return](../screens/pause/testing.md) per mode. Check the actual clock, nested back actions, focus restoration and exit consequences.
- [ ] Map each action to supported devices. Check focus, remapping, touch targets, screen sizes, safe areas, and accidental repeated input.
- [ ] Make goals and consequences readable. Check contrast, text scaling, non-color cues, subtitles, motion reduction, audio controls, and timing assistance where relevant.
- [ ] Allow for translated text, font coverage, number formats, and accessible instructions.
- [ ] For multilingual builds, check [changed meaning](../localization/change-tracking.md) and [language QA evidence](../localization/linguistic-qa.md) by locale. Flag untested branches and missing human review.
- [ ] Verify [typography acceptance](../typography/testing.md) for supported languages, including approved roles, fallback, dynamic numbers and distribution rights.

### 5. Art, sound, and feel

In the sound review, compare the in-game cue list with the [Asset Library](../../scripts/usage.md#sound-effect-comparisons). Check [Earshot effects and wordless reactions](../audio/game-sfx.md) for timing, repetition and character fit. Check [Mirli dialogue](../audio/character-voices.md) against the approved speaker, script, language and subtitles. Record any exceptions and playback evidence. Keep intentionally silent scenes silent.

- [ ] Define visual hierarchy, scale, palette, silhouettes, animation states, environment readability, and asset budgets.
- [ ] Pair important actions with anticipation, response, and recovery. Tune input latency, camera motion, effects, sound, and optional haptics together.
- [ ] Plan music transitions, sound priorities, mixing, mute behavior, and equivalent cues when playing silently.
- [ ] Track asset origin, usage rights, attribution, placeholders, and replacements.

### 6. Engineering and reliability

- [ ] Establish build and run steps, target hardware, engine constraints, version control, and reproducible test builds.
- [ ] Define who owns game state, transitions, input, simulation time, rendering, and content data. Check pause, focus loss, suspension, and repeated scene loads.
- [ ] Specify save boundaries, version migration, interrupted writes, corruption recovery, and offline behavior. Test reopening after termination.
- [ ] Confirm owner-approved minimum specifications and [device budgets](../optimization/performance-budget.md) for frame time, memory, loading, download and battery where relevant. Verify [regressions](../optimization/regression.md) on representative devices and name untested targets.

### 7. Conditional systems

- [ ] **[Records and rankings](../systems/leaderboards.md)** — check scope, comparability, ties, persistence and player visibility. For online play verify submissions, account isolation and outage recovery. Prove that unverified results cannot affect rewards or promotion. Rehearse season close and corrections when applicable.

- [ ] **[Achievements](../systems/achievements.md)** — verify the scope decision. If included, prove every condition is reachable, check secrecy and one-time rewards, and reconcile the catalog with [target builds](../platforms/achievements.md). Revisit omitted features when distribution requirements change.

- [ ] **Multiplayer** — define authority, matchmaking, synchronization, latency handling, disconnects, rejoining, fairness, and session termination.
- [ ] **Accounts and community** — review identity, privacy, deletion, parental controls, moderation, reporting, and blocking.
- [ ] **Commerce and ads** — trace consent, price display, cancellation, pending transactions, duplicate callbacks, restoration, and reward delivery.
- [ ] **Live operations** — define event schedules, time zones, configuration changes, telemetry consent, support, rollback, and compatibility across versions.
- [ ] **Platform services** — check permissions, sign-in failures, cloud save conflicts, achievements, leaderboards, and platform-specific submission requirements.

### 8. Testing, launch, and maintenance

- [ ] Reconcile [test coverage](../testing/index.md) with change records and milestone evidence. Check actual play, full routes, regression results and outstanding device gaps separately from simulations.

- [ ] Automate deterministic rules and regressions. Exercise boundaries, unusual action order, repeated restarts, and long sessions.
- [ ] Observe a new player without coaching. Record their first action, hesitation, understanding of outcomes, and voluntary retries. Separate observations from interpretations.
- [ ] Test the packaged build on target devices, including clean install, update, save continuity, interruptions, and poor connectivity when applicable.
- [ ] Review distribution assets, age ratings, disclosures, credits, licenses, crash reporting, release blockers, rollback, and post-launch ownership.

- **Review** — lead with blockers, then omissions and deferred work. For each finding give player impact, evidence, and a concrete test or fix. Report coverage by heading for a full audit.
