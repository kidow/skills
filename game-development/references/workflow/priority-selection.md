# Decide what to build next

The agent recommends one action. Explain how failure could change the plan and choose the smallest test that can settle it. Use the owner's existing decisions. Ask one question at a time when direction or scope must change. Follow existing approval rules for changes to established behavior, spending and publication.

## Select the first runnable task

Apply the [genre defaults and design system milestones](genre-priorities.md) to the first experiment. Keep the chosen approach tied to an existing risk.

1. Handle critical defects and protect player data first. If the highest-risk test needs a small prerequisite, make that prerequisite the action. Avoid building a complete subsystem for a single experiment.
2. Apply the [risk matrix](risk-assessment.md) to unresolved assumptions. Rank high impact before low impact, then high uncertainty before low. Break ties by dependencies, reversibility, cost of learning and time to a useful result. Put the best tie-break first in the list.
3. Specify a test, observable signal, consequence if wrong and what waits. If the required device or decision is unavailable, record the blocker and choose the next independent test. Never infer approval or treat a substitute as the missing observation.
4. Reassess on new evidence, a changed constraint, a failed test or a milestone transition. Update the [roadmap](../templates/records.md) and the single Next action together. Keep the reason for past decisions. The full checklist tracks all work, including future work. Its first red item is not a scheduling rule.

## Dashboard record

At development start the agent maintains docs/game/discovery.json. Initialization creates a minimal record for a new project. Existing projects without this file retain their progress.md Next action and existing checks. Adopt this format when a new planning decision warrants it. Reuse tested builds and evidence. A planning-only request needs no new files.

```json
{
  "phase": "discovery",
  "priority": {
    "lead": "Together",
    "risk": "light",
    "system": "Crossing time and detection radius",
    "cues": "One moving silhouette and a visible pool of light",
    "defer": "Final portraits, HUD theme and additional patrols"
  },
  "experience": "Feel exposed while choosing whether to cross a lit orchard.",
  "research": "See comparable play notes R2. Show the patrol before committing to the crossing.",
  "risks": [
    {
      "id": "light",
      "claim": "Players can read the trade-off between speed and exposure.",
      "impact": "high",
      "uncertainty": "high",
      "state": "active",
      "why": "If the patrol is unreadable the route choice disappears.",
      "test": "Build one crossing with a lamp and a moving guard.",
      "signal": "Observe whether players can explain when to wait and when to run."
    },
    {
      "id": "portraits",
      "claim": "Character portraits could improve recognition.",
      "impact": "low",
      "uncertainty": "high",
      "state": "later",
      "why": "The first crossing has one guard.",
      "reason": "Revisit when two guard roles are introduced."
    }
  ]
}
```

- Keep a unique lowercase ID with digits and hyphens allowed. Use high or low for impact and uncertainty. Record the consequence in why. The agent chooses the ratings based on evidence. No project code is run by this ranking.
- **active** adds a current test. **blocked** still counts and requires reason including the unblock step. **later** requires a reason and revisit trigger and stays outside current checks. Do not park a required failure to clear a milestone.
- **resolved** retains the original test plus observed, decision and evidence strings. Cite a build, a planning decision or the same proof already used by a [principle experiment](../principles/index.md). Use [tracked evidence](checklist.md) for automatic rechecks. A result can disprove a hypothesis. Reopen affected assumptions and record the follow-up before expanding work.
- To prioritize critical fixes or a prerequisite, temporarily add an override object with action, why and signal. It takes precedence and clears no checks. Remove it immediately after resolution. Mark dependent risks blocked until their prerequisites hold.
- Use phase discovery for the brief, prototype for [direct play](prototype-experiments.md), slice for a [target-quality path](vertical-slice.md) and production for the [forecast](production-readiness.md). Advance only on evidence. Retain production records during later work. Use the actual milestone in progress.md for alpha, beta and release.

The project dashboard shows the recommendation first, then current checks, critical assumptions, trials and estimates. Later phases add requirements without removing earlier ones. The script checks recorded evidence. Review decisions and readiness against the actual game.
