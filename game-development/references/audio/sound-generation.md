# Generating game sound effects

Use this guide for original non-speech assets during production. Keep generation outside the runtime unless the project explicitly needs live synthesis. Do not add a model dependency to a shipped game just to play a rendered clip.

## Choose by input and constraints

Start with Stable Audio 3 Small-SFX for local text-to-effect or ambience work when its terms and runtime fit. Use the alternatives below for specific requirements. For instrumental music, synthesized UI sounds and FFmpeg delivery, follow [audio production](../production/audio.md).

| Need | Model and inference code | Decision |
|---|---|---|
| An audio language model that generates discrete tokens from text | [MOSS-SoundEffect 8B](https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect) via [MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) | The original MossTTSDelay model predicts audio tokens autoregressively and decodes them into sound. Use the matching tokenizer and original model instructions. The model card lists Apache-2.0. |
| Text descriptions of environmental sounds, movement or creatures | [MOSS-SoundEffect-v2.0](https://huggingface.co/OpenMOSS-Team/MOSS-SoundEffect-v2.0) via [MOSS-TTS](https://github.com/OpenMOSS/MOSS-TTS) | A flow-matching Diffusion Transformer with a Qwen3 text encoder. The card documents 48 kHz output up to 30 seconds and a CUDA inference example. Use the v2 pipeline and seconds parameter. The card lists Apache-2.0. |
| CPU-only local effects generation | [Stable Audio 3 Small-SFX](https://huggingface.co/stabilityai/stable-audio-3-small-sfx) via [stable-audio-3](https://github.com/Stability-AI/stable-audio-3) | The upstream table lists a 433M diffusion model with CPU support. Select the small-sfx preset, specify duration and measure latency locally. Access requires accepting the applicable terms. Check the [Stability license](https://stability.ai/license) before commercial work. |
| Sound synchronized to an existing original animation | [HunyuanVideo-Foley](https://huggingface.co/tencent/HunyuanVideo-Foley) via [HunyuanVideo-Foley](https://github.com/Tencent-Hunyuan/HunyuanVideo-Foley) | Supply a clip and text. Compare generated onsets with contact frames. Check the Tencent Hunyuan Community terms and hardware requirements first. Prefer event-triggered one-shots for actions whose timing varies in play. |
| Noncommercial audio language model research | [AudioGen Medium](https://huggingface.co/facebook/audiogen-medium) via [AudioCraft](https://github.com/facebookresearch/audiocraft) | A 1.5B autoregressive Transformer operating on discrete audio codes. The weights list CC BY-NC 4.0. Exclude this from the default commercial production workflow. |

Review the exact checkpoint, code, tokenizer, dependencies, inputs and applicable output terms separately. A repository license alone cannot establish clearance for a shipped asset. Record the revision and review date in the [rights ledger](../compliance/review.md). Ask before accepting agreements, using paid services or sending private media outside the project. If runtime support is unknown, leave it unverified and propose a recorded or synthesized fallback.

## Prepare a repeatable comparison

1. Start with one cue ID, trigger, intended emotion, onset, tail, loop policy, target platform and mix priority. For pitched menu clicks or tightly timed reward sequences, try deterministic synthesis first. Use a music workflow for a scored track.
2. Confirm available compute and storage. Follow the linked model's current installation instructions in an isolated environment. Pin working versions. Test a single short render before preparing a batch. Do not assume CUDA examples run on Apple Silicon.
3. Describe the source, action, material, perspective, acoustic space and time course. Compare several seeds where supported. Keep the prompt, revision, seed, duration, runtime and raw file for each take. Use identical briefs across models and match listening levels before comparing.
4. Keep a lossless master. Remove excess lead-in without clipping the transient. For loops, choose compatible boundaries, audition a crossfade and listen across several repetitions after encoding. Export in the project's supported format and sample rate.
5. Check the trigger in game, especially during rapid repeats, scene changes and simultaneous UI cues. Reject unwanted speech, tonal music, clicks, clipping, distracting repetition or poorly aligned events. Check on headphones and small speakers. Preserve a visual equivalent for essential feedback. Mark the cue as reviewed only after listening.

## Example briefs and acceptance tests

| Cue | English prompt | Check |
|---|---|---|
| ui_tile | One close, dry ceramic tile click with a bright attack and a brief soft tail in a quiet room. | One tap produces one distinct onset. Repeat quickly under dialogue. |
| step_moss | A single soft boot step compresses wet moss, followed by a faint leaf rustle, close perspective. | Align contact with the footfall frame. Alternate takes and check for an accidental second step. |
| amb_pier | Steady distant water under a wooden pier, gentle breeze, broad outdoor space, even intensity throughout. | Check the loop seam and listen for conspicuous events that recur on every pass. |

For synchronized Foley, annotate the visual contact times first. If animation speed or player cancellation changes those times, split the recording into cues and bind them to runtime events. Retest pause and restart using the [audio checklist](../production/audio.md).
