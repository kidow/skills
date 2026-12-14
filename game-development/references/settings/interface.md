# HUD and interface

Use [comparable game research](../screens/research.md) to propose the smallest useful set of adjustments for each genre, platform and input method. State the player problem, evidence, default and reason for including or omitting each candidate. Consider scale for viewing distance, position for reach or overlap, opacity for scene visibility and per-element visibility for clutter. Compare simple presets with free placement before proposing an editor. Keep existing accessibility commitments independent of optional customization.

For example, a controller-based RPG may benefit from a compact tracker preset, while a touch game may need repositionable controls for thumb reach. Check both assumptions on the target device. Ask one question only when a material tradeoff remains unresolved.

Offer UI scale, readable text sizes, minimap orientation, reticle visibility, damage numbers, tooltips, alert duration and HUD density where applicable. Separate optional decoration from critical warnings. Use the approved [UI direction](../production/screens.md).

Show a representative live preview with simultaneous alerts. Keep Apply, Back and Reset reachable at every scale. Preserve a way to restore hidden controls. Respect safe areas, display cutouts and virtual controls.

Test the smallest supported viewport, longest labels, touch targets and keyboard focus at maximum scale. Verify a hidden HUD still communicates mandatory prompts and offscreen threats.

For movable elements, test overlapping widgets, display changes and a saved layout restored on a smaller screen. Keep controls within usable bounds and provide a reset outside the editable HUD. Check minimum opacity over busy backgrounds. Verify [persistence](persistence.md), cancel and reset without losing unrelated preferences.
