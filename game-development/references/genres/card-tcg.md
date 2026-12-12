# Card games and TCGs — Zones and effect resolution

Specify movement and visibility across deck, hand, public zones, and discard pile. Distinguish card types from individual instances.

## First prototype

Include drawing, paying a cost, selecting a target, responding, and resolving in one turn. Decide how to handle a missing target or insufficient resources.

## Design decisions

Define priority passing, simultaneous trigger ordering, immediate exceptions, and loop termination. Validate deck restrictions at game start and after rules updates.

## Verification

Test empty decks, hand overflow, copied effects, mutually triggering cards, and reconnects. Reconcile creation and removal records with instance counts across zones.

Reference example from [Magic on priority and immediate exceptions](https://www.magic.wizards.com/en/news/feature/magic-rules-blog-mana-abilities).
