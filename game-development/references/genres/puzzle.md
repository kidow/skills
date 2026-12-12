# Constraint solving and level solvability

Specify the initial state, legal moves, solved predicate, and dead ends. Keep a known solution for each hand-authored level. Replay it after rule changes and verify undo restores all relevant state.

Example for a puzzle game with a move limit: start with one move left and solve the board. Verify that victory takes precedence over running out of moves, the reward is issued once, and reopening preserves the result. Confirm the intended precedence from the design before implementing it.
