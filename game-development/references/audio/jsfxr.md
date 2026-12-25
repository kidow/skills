# Pixel art sound auditions

Start with [Earshot](game-sfx.md). Pixel graphics alone do not settle the sound direction. For a pixel art game with effects, include a small listening set in the existing approval round. Skip silent games. Reuse approved families for subsequent cues.

## Make a fair pair

1. Pick a few real triggers covering different jobs. For a platformer try jump, pickup and hit. For a tactics game try focus, confirm and damage. Use fewer when the game has fewer events.
2. Fix the brief for each pair. Match onset to the same frame, intended duration, priority, tail budget and repetition rate. Render Earshot Chip with a recorded design and seed. In [Jsfxr](https://sfxr.me/) start with a related preset, then tune waveform, pitch slide and envelope. Try a short upward interval for a pickup, a quick sweep for jumping or a noise burst with short decay for damage.
3. Match perceived loudness without clipping. Listen alone, then in the same gameplay mix at normal and rapid trigger rates. Compare recognition, sync, masking, harshness and fatigue. Log setup, hands-on edits and render time separately if comparing speed.
4. Present the two labeled WAVs per event in the [Asset Library](../../scripts/usage.md#game-audio-checklist). Ask the owner to listen and choose by family. Allow a mixed result or another pass. Never infer approval from speed or visual style. Until then use the actual provisional tool and leave the decision open.
5. Keep the approved master and both audition files. If replacing a pair, clear its choice and approval before regenerating the dashboard. Recheck changed direction with the owner. Preserve existing approved masters and keep dialogue and music on their own routes.

## Choose playback

Use WAV by default. Render the selected sound offline and play the imported clip. A web target or a Jsfxr listening win alone gives no reason to ship a synthesizer.

1. Try the same trigger with WAV variants and engine controls. If the difference is only volume, pitch or speed, keep WAV.
2. Consider a separate proposal when the waveform or envelope must follow unpredictable gameplay, such as charge intensity changing the timbre on each release. Explain the audible gain over WAV, latency, CPU, dependency cost and fallback. Ask the owner before integration. Keep proposals out of production metadata.
3. If approved, save the resolved settings and game-state mapping. Keep a representative WAV as the library source and test the fallback. Verify low and high inputs, rapid retriggers, cancellation, mute, performance and playback on the target device. For web, check audio unlock after a user gesture. A preview alone cannot verify live playback.

## Record the decision

In `sfx.jsfxr`, use `mode: "wav"` by default. For `mode: "runtime"` also record `benefit` over WAV, `runtime_approval` with the owner's separate decision, `mapping` with input bounds and synthesis controls, and `playback` with observed in-game results and evidence. Keep `source` pointing to a project-local WAV in either mode. Refresh the preview and review when the mapping changes.

Use one source such as `audio/pickup.wav` and keep the following fields inside its `sfx` object. This example shows an Earshot selection. Replace illustrative evidence with the actual listening decision.

```json
{
  "trigger": "Pickup collected",
  "tool": "Earshot",
  "variants": {"Earshot": "proof/pickup-earshot.wav", "Jsfxr": "proof/pickup-jsfxr.wav"},
  "pixel_ab": {"choice": "Earshot", "approval": "Owner chose the shorter tail for pickups in audio review 2"}
}
```

For a Jsfxr selection set both tool and choice to `Jsfxr`, explain the sound fit in `reason` and add `jsfxr`. Include the exact version, preset (or custom) and full resolved params. Related Jsfxr cues can reference the family decision with `jsfxr.approval` instead of repeating the audition. Preserve the original params even if using the editor. Capture numeric edits manually if needed.

With the [Jsfxr library](https://github.com/chr15m/jsfxr), save the object returned by `sfxr.generate("pickupCoin")` after tuning, then render with `sfxr.toWave(params)`. Check clipping. Random preset generation and noise may vary, so archive the actual chosen WAV. Verify import, retriggers, cancellations, volume and mix in the target build before marking the cue verified.
