# Input, nesting and time

## Route one action once

Map a logical Pause or Back action to Escape on desktop where available, the platform menu button on controllers and an accessible on-screen target for touch. Respect remapping, host-reserved keys and system navigation. Display the actual binding. In a browser, test Escape when fullscreen or pointer capture consumes it. Provide an alternate visible control and a user gesture to restore capture when necessary.

Give the topmost active surface first refusal. Finish text composition or cancel binding capture before closing a dialog. Handle a dirty settings page through [apply or cancel](../../settings/persistence.md). Close a child to its parent, then close the pause root to gameplay. Example: play → Escape → menu → settings → Escape → menu with Settings focused → Escape → play. A dialog adds one more back step.

Use press edges, ignore auto-repeat and consume each transition event. Do not let the same press open and close the menu, skip a cinematic or trigger an action on the first resumed frame. Require release of held activation controls before accepting a new action. Keep keyboard, controller, pointer and touch navigation exclusive to the active surface. Play one approved UI cue per accepted action.

## Own and release the pause

On first open capture the prior clock speed, input mode, cursor capture, focus and audio state. Apply the mode's pause policy before the opening animation. Keep UI input, animations and save feedback on a clock that remains active. Specify behavior for physics, AI, cooldowns, timers, dialogue, gameplay audio, music and network updates. Do not advance stopped systems by the wall time spent in the menu.

Represent independent pause reasons such as focus loss, a disconnected device and the manual menu separately. Closing a child or regaining focus must not release another reason. On the last valid resume restore the original state once, including any slow motion or pre-existing mute. Reconcile settings changed in the menu with temporary ducking. Do not overwrite a newly chosen volume.

If resuming requires a countdown, gate gameplay input until the agreed cue and synchronize the clock and sound. Cancel stale resume callbacks on scene replacement, results or disconnect. During noninterruptible transitions explicitly block or defer pause to a safe point and test repeated requests. Handle OS suspension and save recovery separately from opening a menu.
