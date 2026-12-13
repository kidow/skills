# Discovery and positioning

## When to research

At initial planning, identify the player, target device, session length and the decision that makes the game distinctive. Even for a small experiment, briefly examine a comparable mechanic. Reserve broad market analysis for a planned release. Ask about commercial goals, time, budget, regions and unacceptable business models when unresolved.

Before designing or substantially revising a major system, identify one consequential question about its rules, architecture or player experience. Examples include how to prevent a resource dead end, keep generated maps solvable or migrate saves. Reuse relevant findings unless the constraints, evidence or decision have changed. Routine fixes do not need a new survey.

## From references to a decision

1. Inspect comparable games for the player-facing behavior. Read developer articles or postmortems for intent, trade-offs and failure cases. Inspect relevant GitHub implementations and tests for edge cases. Prefer direct evidence and check the applicable release or commit. Treat popularity as a discovery signal only.
2. Separate direct observations, developer claims and hypotheses. Explain how differences in audience, controls, scope or business model affect the comparison. Identify which principle transfers and which details should stay unique to this game. Check licenses before reusing code or assets.
3. Record the question, dated source links, relevant evidence, chosen adaptation, rejected alternative and a test in the project decision log or the brief for a small experiment. Cite sources next to the decisions they informed. Disclose inaccessible sources or gaps. Never claim to have played a game based on a store listing.
4. If a finding conflicts with an approved decision, explain the conflict and offer a compatible alternative. Wait for the owner's decision before changing direction.

Example: when reviewing offline production, compare how other games explain storage limits and inspect how a reference implementation handles interrupted claims. Test a full inventory and two consecutive resumes. Keep the project's own reward rates unless the results justify changing them.

## Release positioning

Compare a direct alternative, an adjacent experience and a substitute on the target device. Record dated storefront URLs, first meaningful action, session stopping point, interaction cost, price model, accessibility and recurring review themes. Separate observed behavior from store claims and player anecdotes. Do not infer sales from reviews.

Write a testable promise in the player's language. For example, a commuter can finish a route puzzle between stops without losing a move when interrupted. Show that interaction in the first playable, test resuming, and cut features that obscure it. Revisit the promise if testers describe a different benefit.
