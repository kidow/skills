# Developer principles for the game in front of you

Start from a real uncertainty in the approved brief, playtest or build. Select only the relevant sources. Skip this exercise when it would add no decision value. No genre inherits a required list.

## Choose by question

| Current uncertainty | Guide and source |
| --- | --- |
| Does the best move ever change? | [Meaningful decisions](fun-and-decisions.md) · Sid Meier · Firaxis Games · Civilization series |
| Can we feel the hook before funding production art? | [Core fun before final art](prototyping.md) · Hisashi Nogami · Nintendo · Splatoon |
| What can we cut and still ship the promise? | [Scope control and feature freeze](scope-and-finishing.md) · Derek Yu · creator of Spelunky |
| What is behind the requested fix? | [Diagnose player feedback](player-feedback.md) · Mark Rosewater · Wizards of the Coast · Magic: The Gathering |
| What breaks after hours of progress? | [Developer playthrough](continuous-playtesting.md) · kovarex · Wube Software · Factorio |
| Did this build actually get slower? | [Performance regression](optimization.md) · kovarex · Wube Software · Factorio |
| Will content updates respect existing saves? | [Feedback during development](early-access.md) · Supergiant Games · Hades |
| What would make the next session worthwhile? | [Reasons to return](long-term-engagement.md) · Unnamed Supercell team member · quoted by Ilkka Paananen · Supercell, maker of Clash of Clans |

## Turn an insight into a decision

1. Lead with the specific moment in this game and why it matters. Identify the player, their options, the current constraint and what is unknown. If the game is still a brief, label predictions as hypotheses.
2. Name the speaker, developer or studio, the associated game and original source. Distinguish individual remarks, unattributed team comments, official studio text and reported speech. Keep quotations exact. Label translations and explain them in the owner's language. Examples in the guides are original applications, never claims about what the cited developer did.
3. Transfer one idea. Explain a difference between the source game and ours that could invalidate it. Propose a small reversible comparison with a baseline, one variable and a signal that would change the recommendation. Reuse [existing play sessions](../workflow/playtesting.md), builds and [performance evidence](../workflow/delivery.md). Avoid new analytics or external publication by default.
4. Show the likely benefit, cost and trade-off. Apply established decisions and delegated work. Ask one consequential question at a time before changing direction, scope or established player-facing behavior. Preserve existing approvals. A suggestion alone creates no task.
5. After the test, report what happened separately from interpretation. Keep, revise or drop the idea and explain why. Record a follow-up in the normal backlog if needed. A negative result can settle an experiment. A decision to revise cannot certify that the fix works.

For example, in a single-session mystery, a retention target could encourage an unnecessary daily reward. The useful question is whether players want to investigate a second clue before leaving. Compare a direct exit with one that reveals an unresolved contradiction. Watch whether players voluntarily inspect the clue and still feel the ending is complete.

## Dashboard record

The agent maintains docs/game/principles.json as a compact array of active proposals and committed experiments. Omit it when unused. Use the guide filename without .md and a unique lowercase ID. Keep text concise and safe for offline review. Example for a prototype with a lantern that consumes fuel

```json
[
  {
    "id": "lantern-crossing",
    "principle": "fun-and-decisions",
    "state": "proposed",
    "situation": "The orchard shortcut always wins because fuel has no later use.",
    "experiment": "Replay the same crossing with one fuel-powered lock after the shortcut.",
    "signal": "Can players explain why they would sometimes take the longer lit route?"
  }
]
```

When a trial is actually agreed or committed within delegated scope, change state to committed. Keep that state after recording the outcome. Add the following fields to the same object using real findings. Illustrative values only

```json
{
  "build": "prototype-07",
  "observed": "Both testers spent the fuel before they could see the lock.",
  "decision": "revise",
  "reason": "The cost was invisible at the fork. Show the lock from the orchard entrance.",
  "evidence": "Owner session 7, crossing replay at 00:38"
}
```

Use keep, revise or drop. A project-relative file: reference or tracked @sha256 source follows the [shared evidence rules](../workflow/checklist.md). On a changed hypothesis, clear obsolete outcome fields or create a new ID and retain the prior decision. Never demote a committed test to avoid an unresolved check. A missing device leaves the experiment open. A completed check confirms the decision record, not the quality of the design. Update the [dashboard](../../scripts/usage.md#local-dashboard) after changes.
