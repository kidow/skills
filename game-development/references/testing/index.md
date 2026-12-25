# Game testing routes

Start with the [test strategy](strategy.md). Select only the guides that cover the change and its likely failures. Reuse the game's fixtures, commands and evidence. For a new project design a testable first interaction alongside the rules.

## Select checks by risk

- [Change-based P0, P1 and full runs](../../scripts/usage.md#change-based-tests)

- [Change impact, temporary state and retention](targeted.md)
- [Rules and boundary tests](unit.md)
- [Subsystem boundaries](integration.md)
- [Play through the running game](e2e.md)
- [Agent play and simulation](automated-play.md)
- [From internal checks to player feedback](playtesting.md)
- [Balance experiments](balance.md)
- [Visual and motion regression](visual-regression.md)
- [Performance measurement](performance.md)
- [Stress and endurance](stress.md)
- [Target coverage matrix](compatibility.md)
- [Accessible play checks](accessibility.md)
- [Save and upgrade failures](save-recovery.md)
- [Shared session correctness](multiplayer.md)
- [Defect reproduction and regression](regression.md)
- [Local and continuous checks](ci.md)
- [Milestone and release verification](release.md)

## Example selections

- Web puzzle move: test legal and rejected moves, then solve a reachable board from player input and retry. Add visual checks if feedback changes.
- Mobile idle reward: compare elapsed-time calculations, simulate interrupted claims and suspend a running build. Test on a device before claiming real resume coverage.
- Shared match settlement: combine service integration, two-client reconnect, persistence and a full match. Check that a second match remains independent.
- Menu-only change: verify focus, cancel, settings persistence and appearance. Skip unrelated economy simulations unless the menu changes rewards.

Use [debugging](../engineering/debugging.md) to isolate faults, [project records](../templates/records.md) to track evidence and [release QA](../quality/release.md) for escalation. Follow the [owner playtest](../workflow/playtesting.md) before expanding the prototype.
