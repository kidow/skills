# HUD, resources and quick slots

Evaluate [HUD customization](../settings/interface.md) against the genre, target device, input method and comparable games. Recommend only controls that solve a demonstrated player need. Preserve accessibility support even when the layout is fixed.

List player decisions before drawing bars. For each signal record its source, urgency, time available to respond, location, visibility rule, alternate channel and fallback if the source is missing. Mark the actual play area that must remain clear, including subtitles and touch zones.

| Need | Presentation candidate | Boundary |
|---|---|---|
| Immediate survival | Health or shield, shape and low-state cue | Rapid threshold crossings, max changes, temporary protection |
| Next action | Energy, charges, cooldown or affordability reason | Enough resource but action disabled by another rule |
| Ongoing condition | Grouped status icons with stacks, remaining duration and details | Removal during inspection, overflow, simultaneous opposing effects |
| Long-term progress | Experience change on gain and exact values on demand | Multiple levels gained in one update |
| Frequent selection | Active slot, current binding, count and availability | Empty stack, item moved, remap and page switch |

Compare persistent, contextual, on-demand and in-world variants. Use world-integrated displays only when they remain readable during motion and occlusion. Provide equivalent information when the object leaves view. Reserve quiet space around the action. Introduce hysteresis for repeated low-state warnings without delaying urgent changes.

Treat quick slots as references when the inventory owns items. Define whether a slot follows an instance, item type or action. Preserve intent on depletion. Separate rebinding from activation and show the active controller page. See [Factorio's quickbar rationale](https://direct.factorio.com/blog/post/fff-278) and [FFXIV hotbars](https://na.finalfantasyxiv.com/uiguide/know/know-hud/hud-name.html).

Capture calm, peak load, critical state and recovery in the same scene. Test no sound, high contrast, HUD suppression, simultaneous alerts, respawn and spectator transitions where supported. Ask what the player would do next. Use [combat feedback](combat.md) and [notification priority](notifications.md) only as needed.
