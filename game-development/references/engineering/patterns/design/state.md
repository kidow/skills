# State

**Use when** — Contradictory flags allow dashing while stunned or reviving after death. A boss needs explicit phases.

List exclusive states, triggers, guards and entry and exit effects. Separate independent axes such as locomotion and equipment. Ignore callbacks from the prior state generation.

**Simpler alternative and cost** — Start with an enum and switch. A class per state or a cross-product of independent actions adds unnecessary transitions.

## Adapt to the project

- Godot — Keep rules in a state owner and drive animation from committed transitions.
- Unity — Use an enum or state objects to drive presentation. Keep gameplay authority outside animation callbacks.
- Web — Reduce tagged state and events to a next state and explicit effects.

## Migration and regression

Migrate one exclusive group. Try a forbidden input, simultaneous stun and attack, a late animation callback, and retry. Verify exactly one exit and entry.

Keep the old behavior as a comparison fixture until parity is demonstrated. Record the affected owner and evidence in [Architecture](../../../../scripts/usage.md#architecture). See [selection](../selection.md) for engine references and [Robert Nystrom's State chapter](https://gameprogrammingpatterns.com/state.html).
