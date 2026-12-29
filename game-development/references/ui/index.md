# Gameplay UI task directory

For new pixel HUDs, panels and title screens, evaluate [OpenFX](../pixel-art/openfx.md) first. Use the selected screen direction and approved typography. Compare exported bounds with real controls in UI Inspector.

Follow [Game UI Database and screen review](game-ui-database.md) to connect research and in-game evidence through UI References and UI Inspector.

Start from the player's decision. Load one affected surface and the shared behavior it needs. For a spacing fix, inspect the approved component and its neighbors. Skip unrelated genres, systems and research.

## New game or major redesign

1. Follow [screen research](../screens/research.md) and consult the [UI reference library](references.md). Start with games in the same genre on the target platform. Then compare other genres that handle the same input or information display problem well. Explain which patterns transfer and where the constraints differ before recommending what to keep visible, reveal on demand, place in the world or omit.
2. Map the [screen inventory](../screens/index.md) to the active [genre](genres.md) and [input contexts](platforms.md). Record the task, source of truth, primary action, feedback, cancellation, interruption and recovery in the existing screen record.
3. Preserve the [four-layout comparison](../production/screens.md) after art approval. Use identical content, gameplay state, camera, viewport and provisional font. Show four rendered options and wait for selection. Then compare [four font combinations](../typography/selection.md) on that layout and wait for selection. Reuse approved choices when they already exist.
4. Derive the [design system](design-system.md) from the approved representative screen. Present a [representative interaction preview](../production/motion.md) and wait for owner approval before rolling out the motion rules. Build the remaining screens with shared [components](components.md) without repeating the design vote. Check every screen against the [approved references](../production/consistency.md). Ask only about material changes or unresolved conflicts with the approved direction, one at a time.
5. [Verify](validation.md) the real interaction and related screens. Link evidence to the existing test record.

## Select the surface

| Player task | Guide |
|---|---|
| Read resources, state and available actions | [HUD and quick slots](hud.md) |
| Interpret overlapping effects and readiness | [Combat feedback](combat.md) |
| Orient, explore or mark a destination | [Minimap and world map](maps.md) |
| Inspect, compare, organize and equip | [Inventory](inventory.md) |
| Evaluate an offer and confirm a trade | [Shops](shops.md) |
| Plan prerequisites, spend and refund points | [Skill trees](skills.md) |
| Resume an objective and follow progress | [Quests](quests.md) |
| Understand a term or detailed value | [Tooltips](tooltips.md) |
| Prioritize events and recover missed information | [Notifications](notifications.md) |

Use existing guides for [pause](../screens/pause.md), [settings](../settings/index.md), [achievements](../screens/achievements.md) and [standings](../screens/leaderboards.md).
