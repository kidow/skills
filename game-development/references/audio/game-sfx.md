# Game sound design with Earshot

Default to [Earshot](https://github.com/Leonxlnx/earshot) for game effects, Foley, interface feedback, ambience and wordless reactions. A gasp, pant, monster growl or dialogue blip belongs here. Route intelligible character and NPC lines, even a single shouted word, to [Mirli dialogue production](character-voices.md). For a gasp followed by a line, keep the two cues separate and audition them together. For music follow [audio production](../production/audio.md).

## Set up once

1. Check the existing installation with `earshot make --help` and `earshot sounds`. Reuse a working installation. If absent, follow the [official installation instructions](https://github.com/Leonxlnx/earshot#readme) under existing permissions. A local tool environment can use `uv tool install --from "git+https://github.com/Leonxlnx/earshot.git@<reviewed-commit>" earshot` after replacing the placeholder. Record the version and revision. Keep the generator outside the shipped game.
2. Start with the local catalogue. Basic `make` rendering needs no audio model. Leave optional analysis models, external recordings and remote services out of the initial setup. Check tool terms, source recordings, additional layers and output rights separately in the [rights ledger](../compliance/review.md). Resolve new downloads, agreements, costs or external sharing under existing permissions before proceeding.

## Prepare one representative sound

- Start from a gameplay event. Record a stable ID, listener, purpose, trigger and cancellation rules, priority, bus, onset, tail and loop requirements. Decide which information must also be visible or tactile.
- Match the approved sound family. Specify texture, realism, frequency balance, distance, room, dynamics and intentional silence. Present a representative in-context cue with the existing initial approval set. Reuse approved references. Ask only for unresolved choices or material changes.
- Choose a design in `earshot sounds`. The following examples use Earshot 1.0.0. Render only the needed cue in a fresh working directory to preserve earlier takes.

      earshot make --sound step/pebbles --events 1 --seed 4185 -o step_gravel_01.wav
      earshot make --sound gasp/breath --seed 4186 -o guard_gasp_01.wav

- Listen for the requested material, event count and character. Earshot can return a nearby match for an unsupported request. Check its reported selection and [limits](https://github.com/Leonxlnx/earshot/blob/main/docs/LIMITS.md). Try a more precise ID or layer a [recipe](https://github.com/Leonxlnx/earshot/blob/main/docs/MAKE.md) with controlled offsets, gains and fades. `earshot recipe --example` shows the format. Save the recipe and render with `earshot make --recipe burst.json --seed 4187 -o burst_01.wav`.
- Decode the exported WAV. Measure its actual duration, channels, sample rate, peaks and silence. Check the attack and tail before batching. Keep lossless masters, cue IDs, tool revision, design IDs or recipe, seed, arguments, takes, edits and source rights. See [generation examples](sound-generation.md#example-briefs-and-acceptance-tests).

## Exceptions

If Earshot cannot run after setup or recovery, use Web Audio API placeholders only. Route a short oscillator or filtered noise burst through a gain envelope, ramp down to zero and stop the source. Start browser playback after user interaction. For native games export a temporary WAV via OfflineAudioContext or keep a separate browser mock. Label the cue temporary in the inventory, keep its review pending and replace it with an Earshot take before release. For a catalogue gap, show the closest result and explain the gap before switching tools.

For pixel art games, run the [Earshot Chip and Jsfxr listening comparison](jsfxr.md) before committing to a sound family. Use Jsfxr for the families the owner selects. Keep Earshot elsewhere.

Outside that choice, use direct synthesis for final takes only when exact pitch or timing requires it. For example, schedule a fixed interval for a reward sequence, render at the target sample rate and verify onset and tuning after import. Document the constraint and review the result against the same standards. Tool unavailability alone never qualifies.

## Build the event

Deliver a pre-rendered WAV master by default for both Earshot and Jsfxr. Preserve the recipe separately and let the engine handle target compression. Try a few WAV variants and engine pitch, gain or playback-rate controls first. Rising coin pitches alone rarely warrant a synthesizer.

Only [propose runtime synthesis](jsfxr.md#choose-playback) separately when a concrete gameplay benefit survives that comparison. Keep WAV playback until the owner agrees. An approved sound does not authorize adding a runtime dependency.

- **Layers.** Separate anticipation, contact, body and decay where useful. For a sword, bind the swish to the swing and metal impact to confirmed contact. A miss must not trigger impact. Align transients and check phase in mono. Bake fixed layers together. Keep conditional parts separate.
- **Variation.** For frequent events compare several matched takes, avoid immediate repeats where possible and limit pitch and gain variation to preserve identity. Use deterministic selection during repro tests. Keep recognition-critical warnings stable.
- **State.** For footsteps choose the surface at contact, then gait, equipment and intensity. Provide a neutral fallback. For a health warning use separate enter and exit thresholds and a cooldown. Limit overlapping voices and reserve priority for essential cues.
- **Space.** Keep menu confirmations listener-relative. Position world emitters at the action. Tune near and far gain at gameplay scale. Test panning, moving listeners, occlusion and room transitions. Avoid doubling baked reverb. Keep critical information readable at distance and in mono.
- **Lifecycle.** Crossfade compatible ambience boundaries and audition repeated encoded loops. Stop or fade emitters on cancellation, despawn, scene unload and reset. Respect the game's pause policy, mute and independent volume controls.

## Verify and hand off

When spatial cues influence a decision, use the [engine versus Steam Audio comparison](steam-audio.md) on the same in-game route. Keep source approval separate from runtime rendering.

Publish the master, named variants, isolated layers and trigger notes in [Asset Library](../../scripts/usage.md#sound-effect-comparisons). Include a gameplay recording when timing matters. Add planned entries only at the owner's explicit request.

For the shared art and sound audit, listen alone and in the busiest relevant mix. Exercise rapid repetition, interruption, surface changes, camera motion, muted play and scene reloads as applicable. Check clipping, masking, fatigue, loop seams and redundant cues. Compare with approved references on headphones and small speakers when available. Record observed results and proof. If listening or device playback was unavailable, leave that check unverified. Reopen affected checks after source, trigger, mix or reference changes.
