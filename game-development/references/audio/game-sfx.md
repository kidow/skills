# Game sound design with Mirli Soundbox

Use Mirli for original effects, Foley, interface feedback and ambience. Keep the generator outside the shipped game. For music follow [audio production](../production/audio.md). For spoken lines and character reactions use [character voices](character-voices.md).

## Set up once

1. Look for an existing Mirli or Soundbox installation and launch it. Check the local service at `http://127.0.0.1:17494/api/health` or the configured loopback address. Confirm the app identity, version, device and queue before posting jobs. An occupied port alone is insufficient.
2. If absent, prioritize installing [Mirli Desktop](https://mirli.app/download/) for the host architecture. See [official releases](https://github.com/mirli-ai/soundbox/releases) and [agent setup](https://github.com/mirli-ai/soundbox/blob/main/docs/INSTALL-AGENT.md). Follow existing permissions. Ask for outstanding installation, download or agreement decisions individually. Never assume another project's acceptance.
3. Inspect `GET /api/models`. Prefer Stable Audio 3 Small SFX via audio.cpp, ID `audiocpp-stable-audio-3-sfx`. Reuse installed or loaded models. Confirm available storage, runtime support, [current terms](https://stability.ai/license) and commercial eligibility. Record the actual model and license separately from the application in the [rights ledger](../compliance/review.md).
4. Install only the SFX model and required runtime through the app or its documented download endpoint. For the local API use `POST /api/models/{id}/download` with the required Soundbox header. Poll the returned job with bounded waits. Recheck the existing job before retrying a stalled download. Avoid duplicate jobs, paid providers, unrelated models and global MCP configuration.

## Prepare one representative sound

- Start from a gameplay event. Record a stable ID, listener, purpose, trigger and cancellation rules, priority, bus, onset, tail and loop requirements. Decide which information must also be visible or tactile.
- Match the approved sound family. Specify texture, realism, frequency balance, distance, room, dynamics and intentional silence. Present a representative in-context cue with the existing initial approval set. Reuse approved references. Ask only for unresolved choices or material changes.
- Use the [SFX controls](https://github.com/mirli-ai/soundbox/blob/main/docs/GENERATING-SFX.md) or local API. For example, send this JSON to `POST /api/generate` with application/json.

      {
        "model": "audiocpp-stable-audio-3-sfx",
        "prompt": "Single heavy oak door slams shut, close dry wooden thud, brief iron latch rattle, isolated game effect",
        "duration_s": 3
      }

- Poll `GET /api/jobs/{job_id}` until done or failure. Resolve each result.sounds ID via `GET /api/sounds/{id}`. Inspect the returned file metadata and use the app's export action if necessary. Never hardcode a home directory. Verify that the actual file decodes. Measure its duration, channels, sample rate, peaks and silence. Requested lengths can differ from the export.
- Export lossless masters to the project. Retain the cue ID, model revision, prompt, seed if available, take, edits and source rights. Listen before batching. For input-specific tests see [generation examples](sound-generation.md#example-briefs-and-acceptance-tests).

## Exceptions

If Mirli cannot run after setup or recovery, use Web Audio API placeholders only. Route a short oscillator or filtered noise burst through a gain envelope, ramp down to zero and stop the source. Start browser playback after user interaction. For native games export a temporary WAV via OfflineAudioContext or keep a separate browser mock. Label the cue temporary in the inventory, keep its review pending and replace it with a Mirli take before release.

Only when a cue requires exact pitch or timing may a deliberately synthesized final take replace Mirli. For example, schedule a fixed interval for a reward sequence, render at the target sample rate and verify onset and tuning after import. Document the constraint and review the result against the same standards. Tool unavailability alone never qualifies.

## Build the event

- **Layers.** Separate anticipation, contact, body and decay where useful. For a sword, bind the swish to the swing and metal impact to confirmed contact. A miss must not trigger impact. Align transients and check phase in mono. Bake fixed layers together. Keep conditional parts separate.
- **Variation.** For frequent events compare several matched takes, avoid immediate repeats where possible and limit pitch and gain variation to preserve identity. Use deterministic selection during repro tests. Keep recognition-critical warnings stable.
- **State.** For footsteps choose the surface at contact, then gait, equipment and intensity. Provide a neutral fallback. For a health warning use separate enter and exit thresholds and a cooldown. Limit overlapping voices and reserve priority for essential cues.
- **Space.** Keep menu confirmations listener-relative. Position world emitters at the action. Tune near and far gain at gameplay scale. Test panning, moving listeners, occlusion and room transitions. Avoid doubling baked reverb. Keep critical information readable at distance and in mono.
- **Lifecycle.** Crossfade compatible ambience boundaries and audition repeated encoded loops. Stop or fade emitters on cancellation, despawn, scene unload and reset. Respect the game's pause policy, mute and independent volume controls.

## Verify and hand off

When spatial cues influence a decision, use the [engine versus Steam Audio comparison](steam-audio.md) on the same in-game route. Keep source approval separate from runtime rendering.

Publish the master, named variants, isolated layers and trigger notes in [Asset Library](../../scripts/usage.md#sound-effect-comparisons). Include a gameplay recording when timing matters. Add planned entries only at the owner's explicit request.

For the shared art and sound audit, listen alone and in the busiest relevant mix. Exercise rapid repetition, interruption, surface changes, camera motion, muted play and scene reloads as applicable. Check clipping, masking, fatigue, loop seams and redundant cues. Compare with approved references on headphones and small speakers when available. Record observed results and proof. If listening or device playback was unavailable, leave that check unverified. Reopen affected checks after source, trigger, mix or reference changes.
