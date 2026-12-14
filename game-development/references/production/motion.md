# Animation and effects consistency

## UI interaction approval

Design a representative interaction sequence around the genre, pace of play and approved art, layout and typography. For example, move focus, confirm a choice, open a panel, change a value and return. Include a signature event such as a reward reveal only when relevant. Keep input feedback immediate and make decorative motion interruptible.

Show the owner one working preview or a recording of the running sequence at normal speed. Demonstrate reduced motion and interruption in the same review. If playback is unavailable, report the gap and leave approval open. Wait for approval before applying the sequence across screens. Reuse an existing approval when it covers the current direction.

Link the approved preview in the [consistency record](consistency.md). Capture triggers, duration, easing, movement range, sound, haptics, cancellation, focus restoration and reduced-motion behavior in the [shared UI system](../ui/design-system.md). Reuse these rules across components and verify each instance. Ask again only for material changes or unresolved conflicts.

## Timing and verification

Create a timing sheet for each action family. Mark input, anticipation, commitment, contact, recovery and interruption. Bind gameplay to the simulation event and align poses, audio, particles, camera and haptics to it. Decide how queued input behaves during pauses, hit stops and scene transitions.

For sprites, inspect anchors and silhouette frame by frame. For rigs, compare root motion with gameplay movement and check blends at direction changes. For looping motion, inspect the wrap from last frame to first. For effects, specify palette, emitter shape, lifetime, maximum coverage, falloff, blending and overlap limits. Keep essential cues readable with optional effects disabled.

Compare a candidate with the approved clip at matching timestamps and normal speed. Check short and long presses, repeated actions, interruption just before and after contact, varying frame rates and reduced motion. Confirm that no detached particles, duplicate sound or camera offset survives reset. Profile the busiest expected overlap on the target device.
