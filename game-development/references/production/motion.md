# Animation and effects consistency

Create a timing sheet for each action family. Mark input, anticipation, commitment, contact, recovery and interruption. Bind gameplay to the simulation event and align poses, audio, particles, camera and haptics to it. Decide how queued input behaves during pauses, hit stops and scene transitions.

For sprites, inspect anchors and silhouette frame by frame. For rigs, compare root motion with gameplay movement and check blends at direction changes. For looping motion, inspect the wrap from last frame to first. For effects, specify palette, emitter shape, lifetime, maximum coverage, falloff, blending and overlap limits. Keep essential cues readable with optional effects disabled.

Compare a candidate with the approved clip at matching timestamps and normal speed. Check short and long presses, repeated actions, interruption just before and after contact, varying frame rates and reduced motion. Confirm that no detached particles, duplicate sound or camera offset survives reset. Profile the busiest expected overlap on the target device.
