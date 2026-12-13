# Agent play and simulation

Pick one question per run. A scripted input sequence catches broken routes. A goal-directed player checks reachability. Seeded random legal actions explore unusual sequences. A rules-only bot estimates outcomes without exercising rendering or controls. Label the execution mode.

Define observable state, available actions, success, failure, permitted waiting and an action or time budget before running. Start from a known fixture. Observe → choose a legal action → send it once → wait for visible progress → verify state. Save the action trace and random seed. Avoid real accounts, purchases and public matches.

Track meaningful progress such as unlocked exits, board changes or completed objectives. Detect repeated state and action pairs and prolonged stalls. Distinguish intentional idle time and loading from a softlock. A timeout or a bot losing is insufficient proof of impossibility. Replay suspicious sequences in the running game and shorten them before filing.

Vary strategies, input timing and starting conditions. Report explored paths, skipped states, failures and unresolved cases. Never infer enjoyment or player accessibility from completion rates alone.
