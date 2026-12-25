# Agent play and simulation

## Combat coverage

When bosses or equivalent encounters exist, enumerate each supported encounter and legal weapon or loadout family from game data. Run one seeded trial per valid pair on combat changes. Generate combinations at runtime. Record unsupported combinations separately. Include shared movement or physics changes that affect these fights. Start from an isolated fixture, then use only player-visible information and ordinary controls. No direct damage, teleportation, hidden state queries or victory flags.

Record build, boss, loadout, seed, clear or failure, elapsed simulation seconds, HP lost, healing and timeout. Keep a short input trace for failures. Compare against the prior build and replay unexpected outcomes with rendering. One victory demonstrates a viable path for those conditions. Difficulty and enjoyment still require people.

For [Godot command-line runs](https://docs.godotengine.org/en/stable/tutorials/editor/command_line_tutorial.html), use the project's existing test runner or a project-owned SceneTree script. For example, after implementing the harness, run `godot --headless --path . --script res://tests/encounters.gd -- --seed 42`. Parse user arguments, bound ticks and wall time, report discovered and executed counts and exit nonzero on failure or zero expected coverage. Headless audio and rendering cannot verify presentation. Exclude the harness from exports.

## General agent play

Pick one question per run. A scripted input sequence catches broken routes. A goal-directed player checks reachability. Seeded random legal actions explore unusual sequences. A rules-only bot estimates outcomes without exercising rendering or controls. Label the execution mode.

Define observable state, available actions, success, failure, permitted waiting and an action or time budget before running. Start from a known fixture. Observe → choose a legal action → send it once → wait for visible progress → verify state. Save the action trace and random seed. Avoid real accounts, purchases and public matches.

Track meaningful progress such as unlocked exits, board changes or completed objectives. Detect repeated state and action pairs and prolonged stalls. Distinguish intentional idle time and loading from a softlock. A timeout or a bot losing is insufficient proof of impossibility. Replay suspicious sequences in the running game and shorten them before filing.

Vary strategies, input timing and starting conditions. Report explored paths, skipped states, failures and unresolved cases. Never infer enjoyment or player accessibility from completion rates alone.
