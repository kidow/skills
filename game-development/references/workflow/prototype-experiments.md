# Test the reason to play

Start with one promising direction. Compare two or three playable alternatives only when the central appeal is still uncertain or credible directions compete. An obvious input bug calls for a fix and retest. A single failed prototype does not require making three games.

## Design a cheap, decisive experiment

For [multiplayer](../multiplayer/testing.md), automate routine repetitions and play together with real people at least once before accepting the core experience. Keep an unavailable group session open and continue independent work. Record the result in [mp.human](../multiplayer/records.md).

- Name a prediction and what would disprove it. Set a stopping point appropriate to the risk. A paper turn, a timing sandbox or a network spike can reduce uncertainty before implementation. These cannot replace direct play of the promised loop.
- Follow the [first playable](prototyping.md). Keep only the feedback essential to the question. A rhythm game needs accurate sound and input. A tactics game can use tokens. A game about cooperation needs a real interaction between players.
- Compare the same starting state, controls, goal and representative device. Vary a single rule when possible. For competing directions, state the different hypotheses and shared evaluation criterion. Avoid giving one option a presentation advantage.
- Run the automated checks and two complete cycles per candidate. Give the owner the playable versions and capture [fun, confusion and retry](../mechanics/playtest.md) in the existing review. Separate what the owner did from what the developer inferred.

In [Nintendo's Splatoon interview](https://iwataasks.nintendo.com/interviews/wiiu/splatoon/0/1/), Amano describes how having a playable prototype helped an idea stand out. The [Experimental Gameplay Project](https://www.gamedeveloper.com/game-platforms/how-to-prototype-a-game-in-under-7-days) used constrained experiments. Carry over the constraint that answers your question, without imposing a universal deadline.

## Record the decision

Extend [discovery.json](priority-selection.md#dashboard-record) with phase prototype and these fields. Replace the illustrative observation with an actual session. Add another row only for a real comparison.

```json
{
  "prototypes": [
    {"name":"Lamp crossing","build":"p2","observed":"Waited for the turn, then dashed on retry.","evidence":"Playtest P2, runs 1 and 2"}
  ],
  "feedback": "Owner enjoyed timing the dash and could read the patrol after the visibility fix.",
  "verdict": "advance",
  "decision": "Keep the lamp rule. Reuse one guard for the first room."
}
```

Update the linked risk with the observation, decision and evidence. Keep the phase open if the owner has not played. Record the existing owner review as verdict advance, iterate or stop. A completed experiment can result in revising or dropping the idea. Only advance after owner support for the premise and verified fixes. Ask before a change of direction. Stop at a prototype when that is the requested deliverable.
