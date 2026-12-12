# Progression validation

Search states of (location, abilities, key counts, persistent flags, one-way changes). Start at each legal spawn. Enumerate legal actions, apply their effects and visit unseen states. Check that intended goals are reachable. Then search backward from valid goals over recorded edges. Any reachable nonterminal state with no path back to a goal or intended recovery deserves inspection.

Example: one consumable key opens either a bonus room or a mandatory gate. A path to the gate exists, yet taking the bonus first can strand the player. Provide a replacement, make the key reusable or signal and support a reset. Account for consumed resources in the state key.

Bound large searches by abstraction and document uncovered combinations. Try sequence breaks, early objective completion, skipped NPCs, failed encounters, teleport, backtracking and checkpoint restoration. Reproduce issues with the real camera, collision and save system. Record start state, steps, expected destination, observed blocker and regression case.
