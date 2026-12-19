# Screen inventory and routes

Start with [comparable games](research.md) before selecting screens. Trace the proposal to the evidence and record decisions as they are resolved.

At planning time trace a first session, a returning session and an interrupted session through the requested milestone. Start with the core action. Add a screen only for a decision, feedback or recovery the player needs. A state can be an overlay, inline control or host action. For existing work reuse the approved flow and inspect changed paths and their neighbors.

Keep the inventory in the [project records](../templates/records.md). Track planned, built, verified, blocked and excluded states with a reason for exclusions. Mark unresolved choices open. Separate prototype and release scope. Revisit when a platform, input method, save model or online feature changes.

| ID | Trigger and player goal | Surface and devices | Back, interruption and recovery | Milestone and status | Test evidence or exclusion |
|---|---|---|---|---|---|
| S1 | Return to a saved puzzle | Resume tile, touch and keyboard | Back to puzzle list, keep progress on load failure | Slice, planned | Restore the last valid move after relaunch |

Map HUD, inventory, shops, objectives, help, collections and achievements only as the loop requires. Follow [screen behavior and visual approval](../production/screens.md) for focus, layout, timing and visual consistency. Select [settings](../settings/index.md) separately. Load only the relevant guides below.

## Entry and progression

- [Launch and first run](boot.md)
- [Title research, design and approval](title/index.md)
- [Title, profile and main menu](main-menu.md)
- [Starting a new game](new-game.md)
- [Continue, load and recovery](save-load.md)
- [Challenge selection and assists](difficulty.md)

## During and after play

- [Gameplay UI](../ui/index.md) — Route HUD, maps, combat feedback, inventory, shops, skills, quests, tooltips and notifications by player task.

- [Records and leaderboards](leaderboards.md) — Personal bests, player position, rankings, filters and submission feedback.

- [Achievements](achievements.md) — Choose native or custom presentation, protect secrets and coordinate unlock notifications.

- [Pause, interruption and return](pause.md) — Escape, menu layout, contextual actions, clock policy and recovery
- [Loading and service interruptions](loading.md)
- [Failure, results and ending](results.md)
- [Credits and acknowledgements](credits.md)
- [Confirmations, errors and notifications](dialogs.md)

## Walkthroughs

- A single-session web puzzle can start on the board, show inline help, pause and retry, then return to the puzzle list. Exclude slots and Continue if nothing persists.
- A desktop campaign can start at profile selection, offer Continue or New Game, enter difficulty selection, then proceed to a checkpoint. Exercise pause, load, failure, ending and credits. Check missing saves and disconnected controls.
- For a shared match add lobby, matchmaking, reconnect and settlement. Treat opening the menu and pausing the simulation as separate decisions.

Before closing a milestone, walk each included route on its target device. Attach a build identifier and evidence for success and cancellation or failure. Keep untested paths open.
