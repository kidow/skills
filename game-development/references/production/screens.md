# Game screens as a state graph

## Choose the interface direction

When the UI direction is open, start from the approved art style. Capture one representative scene without the interface and reuse that exact background for all four designs. Keep the camera, game state, viewport, text, values, available actions and input method identical. For a UI-only game use the same content and task in all four.

Render four distinct UI mockups labeled A–D in a 2×2 comparison. Provide individual views at the intended display size. Vary information hierarchy, placement, density, icon treatment and control shapes within the approved visual language. Hold the provisional font family constant. Include only relevant elements such as the HUD, buttons, health bars or inventory. Check legibility, focus visibility, safe areas and obstruction of play in every option.

Ask the owner to select a layout and wait. Then run the separate [four-way font comparison](../typography/selection.md) on that layout before producing other screens. If rendering is unavailable, report the blocker and leave the choice open. Record both approvals, layout rules, spacing, typography, control states and responsive behavior in the [reference set](consistency.md). Reuse approved choices across sessions unless their direction changes.

Run the general four-layout comparison once on a representative screen. After layout and font approval, produce other screens using the approved system. Adapt the composition to each task. [Title production](../screens/title/index.md) has its own concept and working-build approvals. Verify other screens and states without requesting a new design vote. If a material change or unresolved conflict would alter the approved direction, show the affected view beside the baseline, explain the impact and ask one decision before changing it.

## Map screen behavior

For gameplay surfaces, use the [UI task directory](../ui/index.md). Derive shared styles from approved samples and link to the same project record.

Use the [screen inventory](../screens/index.md) and [option records](../settings/index.md) to map the selected scope to the approved interface. Link transitions to the corresponding records instead of maintaining a second checklist.

Walk through the intended session and list only screens it needs. For each, record entry trigger, visible objective, primary action, back behavior, focus target, simulation clock, sound policy, persistence and recovery. Draw edges for interruptions and cancellations as well as success.

| Screen family | Design decision | Regression to try |
|---|---|---|
| Title, profile, continue | Explain available saves, progress and destructive choices | Missing or incompatible save, cancel overwrite |
| HUD and minimap | Prioritize urgent signals, preserve playable space, show offscreen cues | Small viewport, high contrast and several simultaneous alerts |
| Inventory, equipment and shop | Compare changes before commitment and distinguish preview from ownership | Full bag, stale price, insufficient funds, repeated confirm |
| Skills, quests and maps | Explain locked prerequisites, current step and next destination | Alternate path, completed objective before acceptance, respec |
| Dialogue and tutorials | Preserve speaker, intent, readable timing and replay access | Long lines, skip, interruption, focus restoration |
| Results, pause and retry | Clarify what was saved, earned or reset | Held input crossing a transition, repeat reward, quick retry |
| Settings, loading and errors | Preview, apply, undo and recover without losing state | Device disconnect, invalid resolution, lost connection |

Reuse the same status names, icon meanings, typography, spacing, sound cues and action order across screens. Test controller, pointer, touch and keyboard only where supported. Walk a complete session without audio, with expanded text and with reduced motion. Compare each screen and its states to the approved scene and [UI reference](consistency.md).
