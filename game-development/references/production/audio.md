# Sound cues and music transitions

## Plan the cues

Start from a playable sequence. List the sounds that explain a decision, confirm an action or establish a place. Leave room for silence. For each cue record its ID, trigger, start and stop conditions, intended feeling, duration, loop policy, priority, voice limit, source, license evidence, runtime path and review status. Reuse the project's existing audio tools and assets when suitable.

## Choose the musical direction

When the game needs music and the direction is open, choose one representative gameplay scene and its intended emotional arc. Produce four distinct original samples, each 15–30 seconds long. Keep the scene, cue purpose and target duration consistent. Vary instrumentation, rhythm, tempo, texture or harmony enough to offer meaningful alternatives.

Present four playable clips labeled A–D at comparable perceived loudness. Include a brief description of each and a way to replay them individually. Ask which direction the owner prefers and wait for their listening feedback. If rendering is unavailable, report the blocker and keep the decision open. Prompts and descriptions alone cannot replace listening.

Record the chosen clip, instrumentation, mood, tempo, meter, motifs and production characteristics in the project direction record. Distinguish shared musical traits from scene-specific variations. For example, preserve a recognizable motif and instrument palette while changing pace for a quieter location. Include the selected clip in the initial reference set and reuse it across sessions. Do not repeat the four-way comparison for every track unless the owner reopens the direction.

## Choose a production tool

| Task | Preferred starting point | When to change course |
|---|---|---|
| Instrumental background music | [Stable Audio 3 Small-Music](https://huggingface.co/stabilityai/stable-audio-3-small-music) for a short theme or loop candidate | For a structured theme or vocals, use music-production with [ACE Music v1 Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash). Keep the ABC score for variations. Consider ACE-Step 1.5 for repainting a section. A prompt alone is not an audio asset. |
| Environmental beds and textured effects | [Stable Audio 3 Small-SFX](https://huggingface.co/stabilityai/stable-audio-3-small-sfx) for material sounds, movement and ambience | Use the [sound generation guide](../audio/sound-generation.md) for alternative models, video synchronization and comparison tests. |
| Short UI cues | Synthesize PCM with Python's math and wave modules. Shape a sine or triangle tone with a brief attack and decay, ending at zero. | Use recorded or generated material when the cue needs a recognizable physical texture. |
| Editing and delivery | [FFmpeg](https://ffmpeg.org/ffmpeg-filters.html) for trimming, fades, level analysis, resampling and encoding | Use an audio editor for manual loop points or repairs that require listening and waveform inspection. |

The two small models share the [Stable Audio 3 library](https://github.com/Stability-AI/stable-audio-3). Select the matching small-music or small-sfx preset. Check available tools, checkpoint access and [current license terms](https://stability.ai/license) for the intended use. Render one representative cue locally before batching. Record the model revision, prompt, seed when supported and processing steps.

If a model is unavailable, use original procedural cues, cleared assets or clearly labeled placeholders. Do not silently switch to a paid API, transmit private material or accept model agreements. Keep generators and model weights out of the shipped game unless runtime generation is an explicit requirement.

## Build and verify the mix

For a music brief, specify scene, player emotion, tempo, meter, instrumentation, motif, intensity and transition points. For example, eight bars of 4/4 at 120 BPM span 16 seconds. Treat this as a target. Check the rendered downbeats by ear before trimming. For adaptive layers, align the same musical timeline and test transitions at several intensities.

Keep a lossless WAV master. Trim excess lead-in, preserve the initial transient and check tails. Match levels in context across music, ambience, dialogue, effects and UI buses. Avoid normalizing every cue to the same loudness. Use FFmpeg to export the chosen engine format, then audition the encoded file across repeated loop boundaries and during interruption.

Map events to cues, priorities, concurrency limits, and visual equivalents. Define music behavior on pause, restart, and scene changes.

Trigger several cues at once. Confirm important signals survive the mix, loops stop on exit, and volume settings persist. Repeat muted.
