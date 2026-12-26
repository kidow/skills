# Accessibility throughout development

Use [Game Accessibility Guidelines](game-accessibility-guidelines.md) when selecting mechanics and [architecture](architecture.md) before building input, feedback and settings. Identify barriers from actual actions using [genre priorities](genre-priorities.md). Read only relevant detail guides.

- [Motor](motor.md): device reach, timing, effort and accuracy.
- [Cognitive](cognitive.md): comprehension, attention, memory and recovery.
- [Vision](vision.md): readability, nonvisual play and motion.
- [Hearing](hearing.md): captions and equivalent cues.
- [Speech](speech.md): microphone-free play and communication.
- [General](general.md): preferences, difficulty, feedback and disclosure.

Review the 28 consolidated Basic checks on every game. Keep shared observations in the [Accessibility record](../../scripts/usage.md#accessibility) and link existing evidence. Never dismiss a barrier merely because its solution is advanced. Distinguish inapplicability from a known unsupported feature. A failed test stays open. Revisit on scope changes.

## Select additional checks

At discovery, prototype, playtest and regression review, trace first launch, the core loop, recovery and required communication. If a player cannot complete a required task with a supported setup, immediately register the barrier as a priority check even when its remedy is Intermediate or Advanced. Reuse a matching Basic record when possible. Describe the blocked action and affected setup. For example, a co-op extraction requiring a spoken response needs a nonverbal route. Keep optional improvements outside required checks until selected.

Implement routine alternatives independently. For substantial changes to core rules, competitive fairness or cost, present the blocked task, alternatives, trade-offs and recommendation. Ask about one unresolved decision at a time before the affected change. Continue independent work. A rejected remedy still needs an alternative. Preserve the barrier description after verification and reopen it if play regresses.

Use [playtesting](playtesting.md) at prototype, vertical slice and release. Compare [store disclosures](store-disclosure.md) with the current package and follow up on anonymized player feedback. Never claim certification or universal access.
