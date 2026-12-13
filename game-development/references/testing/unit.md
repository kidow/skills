# Rules and boundary tests

Use for deterministic rules such as scoring, cooldowns, progression, unlocks, inventory and turn resolution. Identify the smallest observable contract. Pass time, input order and random source explicitly. Reset mutable globals between cases. Keep the expected result independent of the implementation.

For a purchase costing 10, try balances 9, 10 and 11. Assert both inventory and balance. A rejected purchase leaves both unchanged. Exercise zero quantity, the last available unit and two commands in one tick according to the game's rules.

Check invariants across generated inputs, such as conserved card counts or no moves after a terminal state. Log a minimal failing sequence, seed and rules version. Compare floats with a justified tolerance. Reserve engine timing, persistence and focus for [integration](integration.md).
