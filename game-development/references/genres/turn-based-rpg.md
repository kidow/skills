# Turn-based RPG — Initiative and action costs

Distinguish rounds, individual turns, and actions. Fix initiative ties and status boundaries. Use the same calculation for the preview and actual turn order.

## First prototype

Give three characters movement, an action, and a wait option. Preview terrain costs and remaining points. Recalculate if the target changes before confirmation.

## Design decisions

Order queued actions, reactions, incapacitation, and end-of-turn effects. Define how mutually triggering reactions terminate.

## Verification

Test tied initiative, a disappearing target, the final action point, and a mid-turn save. Compare the restored event sequence and next actor to uninterrupted play.

Reference example from [Wesnoth glossary on movement points and zones of control](https://wiki.wesnoth.org/Glossary).
