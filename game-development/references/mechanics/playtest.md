# Playtest observations

Use the [ten questions](playtests.md) as review prompts throughout development. Link findings to the Playtests page and keep the original owner review.

Use the existing [direct play approval](../workflow/playtesting.md) to check enjoyment, clarity and motivation to try again. Include all three in the same review. Do not add another sign-off or infer the owner's judgment from automated runs.

## Before the session

Pick one hypothesis and one behavior that would challenge it. Example hypothesis — choosing between a safe route and a valuable shortcut makes the second run interesting. Counterexample — the player cannot name a reason to take the shortcut or repeats the same route without seeing the choice.

Prepare the exact playable build, starting state, ordinary controls, a neutral goal and a way to stop. Keep debug overlays off. Avoid teaching the answer. If testing a change, keep the task and starting conditions comparable, and note order or prior experience that may bias the result.

## Observe the first loop

Use the game's natural beats. For a short session, sample these moments.

| Moment | Observe | Separate from interpretation |
| --- | --- | --- |
| First 30 seconds | First intentional action, visible goal, missed feedback | Looking around can be deliberate exploration. |
| First 3 minutes | Meaningful choice, perceived cost, failure and recovery | An input miss can resemble a tactical mistake. |
| First 10 minutes or end of loop | Strategy changes, repetition, fatigue, stopping and voluntary replay | Forced restarts and reward collection can inflate repeat counts. |

For a longer game, revisit the first mastery plateau and a late challenge. For a single-pass story, observe desire to continue or explore an alternate outcome. If replay was unavailable, state that explicitly.

## One conversation at the existing review

Invite the owner to describe the most enjoyable moment, anything confusing and whether they wanted to try again or continue and why. Keep it open-ended. Accept a negative answer. Record what happened separately from the reason given. Ask one follow-up only if a decision is still unclear.

- Count comparable sessions once per task. Count sessions completing the task and sessions choosing at least one voluntary retry independently. A session can do both. State when no retry opportunity existed.
- Summarize the three answers and one next test or reason to keep the design. Keep first-time and returning cohorts separate. Exclude names, raw chat, identifiers and recordings from dashboard summaries.
- Put the build and these observations in [balance.json](balance-lab.md) for **Playtest Insights**. It can contain observations alone. Keep explicit owner approval and the build it covers in the existing review record. Anonymous feedback, a completed task or an entered row cannot grant that approval.
- If no human session occurred, leave observations absent and report what remains unverified. A bot or an agent playing the game can establish behavior and timing. Human preference requires human feedback.

## Act on the finding

When a player abandons a run, locate the first divergence between what they expected and what happened. Check understanding, control response, feedback and recovery before adjusting numbers. If the player understood the failure but found every option equivalent, change the trade-off. If repetition erased enjoyment, shorten the repeat path or vary the decision. Change one thing and replay the same beat. Retain a short before/after result and follow [playtest coverage](../testing/playtesting.md) for material failures or milestones.
