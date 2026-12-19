# Prove the first playable interaction

Use this after confirming the brief and before committing to expensive production. Keep [prototype scope](prototyping.md) small. If a game exists, open the last working build, find the first confusing decision and isolate it in its own stack. Preserve local edits. With only a concept image, separate visible details from actual player verbs.

Write five short answers in the existing brief.

1. Fantasy — what can the player experience?
2. Decision — what can change on another attempt?
3. Signal — how will the player notice the result without explanation?
4. Recovery — what resets, what remains and how soon can they retry?
5. Proof — which two inputs from one starting state would expose an illusion of choice?

For example, a shopkeeper can spend the last coin on flour or expand a cold oven. Show the immediate change to inventory and the next sale. Test the oven route without flour, recover with a small order and confirm that retry cannot duplicate the coin.

## First working session

Treat the first hour as a planning aid. Scale it to the engine and the risk. Inspect launch and [recovery](recovery.md) first. Then make a single decision playable using placeholders and normal input. Add one understandable miss and a reset. Improve the least legible moment. End by opening the deliverable outside the editor where applicable and running the [alternate route](../testing/alternative-actions.md).

Use the smallest suitable runtime. A blank browser experiment can use Canvas. Reuse an existing project and lockfile. Avoid migrations, paid calls and new production dependencies to answer a simple interaction question.

If the same approach fails twice, keep the last working version, isolate the broken state and change the hypothesis. Return a launch path, controls, one thing to try differently, verified outcomes and remaining gaps. Wait for [firsthand feedback](playtesting.md) before expanding scope.
