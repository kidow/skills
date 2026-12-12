# Board games — Legal moves and turn order

Specify setup, active players, legal moves, end conditions, and ties. Keep personal information separate from the public board.

## First prototype

Build a turn around selection, preview, confirmation, and handoff. Use one legal move list for highlighting and final validation.

## Design decisions

Define passing when no move exists, consecutive passes, and when simultaneous selections become public. Reassess undo after revealing private information.

## Verification

Test minimum and maximum player counts, final placement, repeated passes, and mid-game departures. Replay setup and action history to reproduce final scores.

Reference example from [Board Game Arena on state design](https://doc.studio.boardgamearena.com/framework-documentation/back-end/game-state-classes/).
