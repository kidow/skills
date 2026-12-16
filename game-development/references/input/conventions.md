# Choose controls by context

Start with player actions before choosing buttons. Give each action a stable ID independent of its translated name. Record device, layout, active context, trigger, alternatives, priority, cancellation and recovery. Use separate contexts for gameplay, menus, text entry, overlays and local players where applicable.

- Keyboard and mouse. Decide whether each binding follows physical location or the produced character. Compare QWERTY and AZERTY. Show the actual label, including punctuation, modifier side where significant and mouse buttons. Test compact keyboards without a number pad. Reserve text composition and platform shortcuts.
- Gamepads. Record physical position independently of Xbox, PlayStation, Nintendo or handheld labels. Check the active platform's confirmation convention, remapping layer, dead zones and player ownership. Do not infer button identity from a letter alone. Update prompts on intentional input and avoid flicker from drift.
- Touch. Check reach on both hands, gesture cancellation, safe areas, simultaneous touches and alternatives for precision gestures. Keep actions reachable when the keyboard appears.
- Shared actions. Document the boundary between tap, hold, double press, chord and sequence. Define whether release consumes the event. Ensure opening a dialog cannot immediately confirm it. Preserve a route out of the settings screen when a device disconnects.

Apply [remapping](../settings/controls.md), [comfort checks](ergonomics.md) and [device tests](testing.md) to each supported path.
