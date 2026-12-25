# Generating game sound effects

Start with the [Earshot workflow](game-sfx.md) for original effects, ambience and wordless reactions. Keep production tools outside the shipped game. Route spoken words to [Mirli dialogue production](character-voices.md) and scored tracks to [audio production](../production/audio.md).

## Reproduce existing Mirli effects

Keep approved Mirli masters and production records intact. When reproducing such an effect, confirm the local Soundbox service identity, version and queue through the configured loopback health endpoint. Inspect the installed model and its terms. For example, Stable Audio 3 Small SFX uses `audiocpp-stable-audio-3-sfx`. Follow the [SFX controls](https://github.com/mirli-ai/soundbox/blob/main/docs/GENERATING-SFX.md) with the original prompt, duration, settings and seed. Check the actual export for missing attacks or truncated tails. Record the original source and reason in the library. A previous project using Mirli for effects does not change the default for new work.

## Choose by input and constraints

Check the selected catalogue design, try alternate seeds and adjust the recipe first. If Earshot cannot meet a specific requirement, explain what is missing. Use the [temporary and precision options](game-sfx.md#exceptions) or obtain approval before adopting a different generator. The models below are optional alternatives.

| Need | Model and inference code | Decision |
|---|---|---|
| An audio language model that generates discrete tokens from text | [MOSS-SoundEffect 8B](https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect) via [MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) | The original MossTTSDelay model predicts audio tokens autoregressively and decodes them into sound. Use the matching tokenizer and original model instructions. The model card lists Apache-2.0. |
| Text descriptions of environmental sounds, movement or creatures | [MOSS-SoundEffect-v2.0](https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0) via [MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) | A flow-matching Diffusion Transformer with a Qwen3 text encoder. The card documents 48 kHz output up to 30 seconds and a CUDA inference example. Use the v2 pipeline and seconds parameter. The card lists Apache-2.0. |
| Text-conditioned diffusion on a CPU | [Stable Audio 3 Small-SFX](https://huggingface.co/stabilityai/stable-audio-3-small-sfx) via [stable-audio-3](https://github.com/Stability-AI/stable-audio-3) | The upstream table lists a 433M diffusion model with CPU support. Select the small-sfx preset, specify duration and measure latency locally. Access requires accepting the applicable terms. Check the [Stability license](https://stability.ai/license) before commercial work. |
| Sound synchronized to an existing original animation | [HunyuanVideo-Foley](https://huggingface.co/tencent/HunyuanVideo-Foley) via [HunyuanVideo-Foley](https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley) | Supply a clip and text. Compare generated onsets with contact frames. Check the Tencent Hunyuan Community terms and hardware requirements first. Prefer event-triggered one-shots for actions whose timing varies in play. |
| Noncommercial audio language model research | [AudioGen Medium](https://huggingface.co/facebook/audiogen-medium) via [AudioCraft](https://github.com/facebookresearch/audiocraft) | A 1.5B autoregressive Transformer operating on discrete audio codes. The weights list CC BY-NC 4.0. Exclude this from the default commercial production workflow. |

Review the exact checkpoint, code, tokenizer, dependencies, inputs and applicable output terms separately. A repository license alone cannot establish clearance for a shipped asset. Record the revision and review date in the [rights ledger](../compliance/review.md). Ask before accepting agreements, using paid services or sending private media outside the project. If runtime support is unknown, leave it unverified.

## Prepare a repeatable comparison

1. Start with one cue ID, trigger, intended emotion, onset, tail, loop policy, target platform and mix priority. Follow the game SFX policy for deterministic synthesis. Use a music workflow for a scored track.
2. For Earshot, preserve the tool revision, design IDs, seed and exact recipe or arguments. For an approved alternative, confirm compute, storage and runtime compatibility before installing the required model in isolation. Pin working versions and test one render before batching.
3. Describe the source, action, material, perspective, acoustic space and time course. Compare multiple seeds where useful. Record generation time separately from output duration, initial setup and retakes. Keep the same brief across tools and match playback levels for comparison while preserving raw masters.
4. Keep a lossless master. Remove excess lead-in without clipping the transient. For loops, choose compatible boundaries, audition a crossfade and listen across several repetitions after encoding. Export in the project's supported format and sample rate.
5. Check the trigger in game, especially during rapid repeats, scene changes and simultaneous UI cues. Reject unwanted speech, tonal music, clicks, clipping, distracting repetition or poorly aligned events. Check on headphones and small speakers. Preserve a visual equivalent for essential feedback. Mark the cue as reviewed only after listening.

## Example briefs and acceptance tests

| Cue | Sound brief | Check |
|---|---|---|
| ui_tile | One close, dry ceramic tile click with a bright attack and a brief soft tail in a quiet room. | One tap produces one distinct onset. Repeat quickly under dialogue. |
| step_moss | A single soft boot step compresses wet moss, followed by a faint leaf rustle, close perspective. | Align contact with the footfall frame. Alternate takes and check for an accidental second step. |
| guard_gasp | A short, startled breath from the guard without words. Start with `gasp/breath`. | Compare with the character's approved voice if available. Listen through the next line for a mismatch, overlap or masked syllable. |
| amb_pier | Steady distant water under a wooden pier, gentle breeze, broad outdoor space, even intensity throughout. | Check the loop seam and listen for conspicuous events that recur on every pass. |

For synchronized Foley, annotate the visual contact times first. If animation speed or player cancellation changes those times, split the recording into cues and bind them to runtime events. Retest pause and restart using the [audio checklist](../production/audio.md).
