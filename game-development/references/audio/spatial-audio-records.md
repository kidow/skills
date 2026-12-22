# Spatial Audio dashboard and checks

Follow the [listening protocol](steam-audio.md) first. Maintain docs/game/spatial-audio.json in the game repository and run the [dashboard refresh](../../scripts/usage.md). The local Spatial Audio section and development checklist use one report. Steam store support, Steam Voice, Asset Library reviews and approved music samples do not activate or satisfy these checks.

## Decide relevance

New projects start pending. Older projects without this record keep their existing checks. Add the file when assessing spatial gameplay. Choose one mode.

- **excluded** — For a game with no spatial decision, record only `{"mode":"excluded","reason":"All puzzle cues are listener-relative UI confirmations"}`. This leaves a reasoned N/A row and hides the panel.
- **compare** — Use when the player depends on localization, distance, obstruction or room acoustics. Compare on at least one viable target and retain the engine path for individual unsupported devices.
- **unsupported** — Only when no relevant target supports a viable comparison. Record reason and compatibility evidence identifying the integration, platform and limitation. Retain the engine path, tests and targets. Do not use this for a missing tester, unavailable device or pending experiment.

## Prepare matched evidence

Example structure with illustrative measurements. Replace every value with real observations. The comparison build and device describe both recordings. Use paths relative to the game root and separate local WAV, OGG, FLAC, MP3, M4A or Opus captures that play on the review device.

```json
{
  "mode": "compare",
  "scene": "Warehouse, footsteps and door latch",
  "build": "Audio trial 3, same scene and inputs",
  "device": "Minimum desktop, stereo headphones",
  "route": "Turn toward steps, close door at 4 s, reopen at 8 s",
  "conditions": "Same dry source and gain, 48 kHz, 512 frames, 20 sources, three 60 s runs",
  "engine": {
    "clip": "reviews/warehouse-engine.wav",
    "mix_ms": 0.8, "frame_ms": 13.4, "underruns": 0,
    "observed": "Steps remained centered after the turn"
  },
  "steam_audio": {
    "clip": "reviews/warehouse-spatial.wav",
    "mix_ms": 1.2, "frame_ms": 14.1, "underruns": 0,
    "observed": "The side was clearer but the closing door masked the latch"
  },
  "integration": "Pinned plugin version and map revision, direct binaural and dynamic occlusion",
  "targets": {
    "Desktop": {
      "renderer": "steam_audio",
      "budget": "Mixer p95 below 2 ms, no underruns",
      "observed": "Peak encounter 1.4 ms p95, zero underruns",
      "fallback": "Native spatializer preserved latch direction in the fallback test",
      "passed": true
    }
  }
}
```

Keep the two windows aligned and the same length. Record p95 mixer and frame times in milliseconds and the number of buffer underruns for equal observation periods. Identify the renderer versions and relevant features in the comparison conditions. The dashboard computes B minus A. It cannot validate a decoder, measure performance, assess perceptual quality or confirm matching scenes. Play both recordings, inspect the trace and verify the actual game. Use synthetic speech for communication tests.

## Decide, verify and refresh

Play either capture to enable the switch button. It starts the other recording at the current playhead with the same volume and mute state. Check that both files seek correctly in the review browser. The player does not align recordings or compensate for capture latency.

1. Present A and B with cost differences and uncertainty. After the owner listens and chooses, record choice (`engine` or `steam_audio`), approval (decision reference), reason and approved_pair (the comparison ID on the page) at the top level. Never create an approval automatically. Changed comparison inputs or clip bytes require review again. Keep one approved pair and update independent target tests without replacing that pair.
2. If Steam Audio is chosen, include integration with the actual plugin version, geometry and bake revision or a reason no bake applies. Match each targets key to a [delivery target](../workflow/delivery.md). For each record the renderer, budget, observed result, tested fallback and passed boolean. Tune reflections first. An engine-only selection cannot silently switch a target to the plugin.
3. For spatial voice or competitive play outside the recorded proximity, radio, custom voice or PvP modes, set spatial_voice or competitive to true. Maintain the [multiplayer record](../multiplayer/records.md) independently. Verify receiver restrictions and compare competitive detection across quality tiers. Confirm material gameplay or fairness changes with the owner before accepting a fallback.
4. For each applicable runtime row, after testing append the displayed @input value to an evidence-backed [checklist entry](../workflow/checklist.md), for example `- spatial.cues | Verified | Device trial 3, correct door and floor @input:<digest>`. Use separate entries for access, integration, voice, fairness and target.NAME as shown. Scope, comparison and decision are derived directly from JSON. Input digests track freshness only. Keep failed measurements, unavailable tests and missing approvals open. The release and community gates use the same inventory.
