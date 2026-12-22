# Spatial audio as a gameplay decision

Use this route on any storefront when the player must locate a threat, judge distance, hear through a wall, follow a sound around a corner or recognize a room. Ask what the player should do differently after hearing the cue. For ordinary menus, non-positional music or a game without meaningful acoustic decisions, keep the engine mix and give the scope reason in the [dashboard record](spatial-audio-records.md).

[Steam Audio](https://valvesoftware.github.io/steam-audio/) renders direction and sound propagation. It can process an existing [effect](game-sfx.md), [NPC recording](character-voices.md) or a permitted decoded voice stream. Preserve the project's creation workflow. [Steam Voice](../multiplayer/platforms/steam.md) captures and compresses microphone audio. The game owns transport, receiver permissions and playback. Do not introduce Steam accounts, networking or a paid service merely to render spatial audio.

## Start small

1. Describe the intended decision, legitimate listeners and failure signal. For horror, let a player infer which side of a closed door is dangerous. For hide-and-seek, make an opponent discoverable only at designed moments. For exploration, test whether a waterfall is still a useful landmark after rotating. Use one credible scene in the prototype. Leave broad baking and room-by-room polish until the direction is approved.
2. Check the [engine and target integration](steam-audio-integration.md). Keep a working engine-only route. If no supported comparison can run on any target, document compatibility evidence and verify the fallback. Missing headphones, a busy device or an unavailable tester leave listening open.
3. Render A with the best reasonable engine-native implementation. Render B from the same game scene with the smallest relevant Steam Audio feature set. Reuse the dry clip, input sequence, geometry, seeded events, emitter position, listener path, output device, mix and duration. Match levels at a common unobstructed reference point. Preserve attenuation during the route. Do not normalize each hidden segment independently.
4. Present both captures, listening notes and measured performance side by side. Ask the owner to choose A or B after hearing them. Record their decision against this exact pair. If the result is inconclusive isolate one variable and retest. A new engine patch or additional room does not automatically require another creative approval. Revisit when the approved comparison or the material player experience changes.

## Choose only the effects the scene needs

| Player problem | First intervention | Failure to catch |
| --- | --- | --- |
| Left/right works but front/back is ambiguous | Evaluate binaural HRTF on headphones while rotating and moving past a stationary source | Reversed axes, listener following the wrong camera, double spatialization from the OS, headset or engine |
| Near and far sound identical | Assign distance attenuation to one layer. Test directivity and air absorption separately | Duplicate falloff, inconsistent world units or a critical cue disappearing |
| A closed door sounds open | Export simplified acoustic geometry. Try direct occlusion before adding frequency-dependent transmission | Open-door mesh still blocks, thin walls leak, character occludes itself |
| A sound behind a corner seems to come through a wall | Compare directional pathing with the direct route. Place probes on reachable routes | Missing paths between floors, stale data after doors move, misleading direction |
| Spaces feel identical | Compare early reflections and reverb using contrasting materials and room sizes | Double tails on pre-reverberated clips, loss of speech clarity, excessive ringing |
| Moving or procedural world | Update only relevant dynamic objects. Test the fully loaded and unloaded scene | Reusing baked data for an incompatible layout, late simulation results or audio stalls |

Use Valve's [source controls](https://valvesoftware.github.io/steam-audio/doc/unity/source.html), [materials](https://valvesoftware.github.io/steam-audio/doc/unity/material.html) and [scene guide](https://valvesoftware.github.io/steam-audio/doc/unity/guide.html) as concrete implementation examples. Confirm equivalent features in the actual integration. HRTF binaural output targets headphones. Preserve a speaker layout path and check downmixing. Pin room geometry and probe data to the map revision. Re-export affected geometry and rebuild relevant bakes after scale, material or layout changes. Validate paths against dynamic obstructions where supported. Keep UI confirmations listener-relative.

## Verify perception and fairness

- Use one labeled timeline, for example a stationary source, a listener turn, a crossing, a door closing and reopening, then a nearby conversation in a busy mix. Measure direction mistakes, time to identify the threat, missed warnings and intelligibility. Ask what was heard before revealing the correct answer. Alternate the order between listeners. A fixed stereo recording cannot prove live head tracking or device switching.
- Compare intended outputs, headphones and small speakers where available, mono downmix, mute, alternate cues, pause, listener replacement, output unplug and restore. Provide a visual or tactile equivalent with the same information boundary. Avoid extra detail about hidden opponents in captions.
- In competitive modes compare detection across quality tiers, input devices and supported fallback paths. In split-screen define whose perspective drives the shared output. Keep AI hearing and authoritative detection independent of the local audio quality. If an alternative changes available information, fairness or a core decision, stop that change and ask the owner.
- For [proximity or radio](../multiplayer/voice-chat.md), authorize recipients before delivery, decode once, attach a local emitter to the correct speaker and test silence after mute, death, team change and reconnect. Keep radio and world paths distinct. Use synthetic speech for A/B evidence. Do not store private player conversations.

## Profile, degrade and ship

Set budgets from the approved [performance targets](../optimization/audio.md). Compare the same release-like workload after warmup on a representative minimum device. Log sample rate, callback frames, active sources, measurement duration, repeat count, mixer and frame p95, worst spikes, underruns and memory. Distinguish audio thread cost from simulation workers. A 512-frame block at 48 kHz lasts about 10.67 ms. It is a scheduling interval, not a safe effects budget. Count deadline misses even if the percentile looks good.

Reduce optional reflection sources, ray count, impulse response duration, order and update frequency first. Bake stable environments where memory permits. Preserve direct localization and responsive door cues. Keep allocations and blocking simulation away from the mixer. See [Steam Audio settings](https://valvesoftware.github.io/steam-audio/doc/unity/settings.html) and [C API integration](https://valvesoftware.github.io/steam-audio/doc/capi/integration.html).

If a target remains unsupported or over budget, test the engine-native fallback on that target only. Keep the selected renderer elsewhere. Document the actual preset, budget, observed result and tested fallback per target. A failed test stays open. Verify the installed package with and without optional libraries where supported. Inspect [Valve's license](https://github.com/ValveSoftware/steam-audio/blob/master/LICENSE.md) and [third-party notices](https://github.com/ValveSoftware/steam-audio/blob/master/core/THIRDPARTY.md) for the pinned distribution. Check middleware, bridges and custom HRTFs separately. Preserve required notices in [release review](../compliance/review.md).
