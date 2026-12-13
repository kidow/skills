# Studio

## Write for a voice

Preserve supplied lyrics unless asked to revise. Define speaker, addressee, concrete action and one hidden fact. Let each verse change what the hook means. Map the album motif to a different object or verb in each track. Replace generic abstractions with a sensory detail the narrator would actually notice. Maintain an artist lexicon of favored images, rejected clichés and rhyme habits.

Draft one line per breath. Mark stressed beats, pickups, held vowels and rests on a subdivision grid. Speak at tempo, sing at the highest pitch and move hard consonant clusters away from fast passages. For Korean check 받침 into the next onset, natural particle placement and stretched vowels. For English check lexical stress, for Japanese count morae. For localization preserve the hook's function and phrase landing before matching syllable counts. Return a singable version with changed meanings flagged. Compare rhyme placement and internal echoes across verses.

## Compose and arrange

1. Choose a comfortable tessitura by testing the hook in two keys. Mark lowest and highest pitches, breaths and octave alternatives. Start with a two-beat motif, vary its last interval and answer with space. Use a shared tone across chord changes. Compare a stable tonic landing against a suspended ending.
2. Write a bar grid of meter, subdivision, chord, inversion, bass, lead, counterline, density and transition. Try I–vi–IV–V against vi–IV–I–V with the same melody. Resolve a secondary dominant to its target or document the deliberate surprise. Keep bass movement distinct from kick attacks.
3. Build a rhythm section first. Move one layer off the grid and check phase and mono. Give each section a new job such as withholding bass in verse two or delaying the first downbeat of the hook. For strings separate sustained harmony and moving inner voices. Check playable ranges, bow changes, transposition and breath against actual players. For synths start from oscillator shape, filter cutoff, envelope and modulation. Compare dry and processed at equal level.
4. Use [lab](../scripts/usage.md) for a chord sketch. For full parts export separate MIDI channels, note velocities, tempo and meter map, plus a concert score and transposed parts as requested. Reopen in the target DAW or notation tool. Verify counts, rests, ties, pickup, bar alignment and playback before delivery.

## Produce

For recording, set the session rate and tempo map, route guide and click to monitoring, test input headroom at the loudest phrase, capture room tone and label takes. Comp to a new playlist, crossfade edit boundaries and preserve raw takes. Print aligned stems from a common start with tails intact. Keep wet and dry versions when effects define the part.

For generation keep a common brief of hook, sections, duration, groove, instrumentation, voice, language, arrangement and exclusions. Inspect installed tools and current official interfaces before executing. Never assume an API exists.

| Target | Translation | Iterate |
|---|---|---|
| ACE Music v1 Flash (default) | [Caption, lyrics, controls and local execution](flash.md) | audition the opening while streaming, inspect the plan, reuse an approved ABC score for arrangement variations |
| ACE-Step 1.5 | [Custom Mode](../ace-step.md), [local comparison procedure](../REFERENCE.md) | use compatible checkpoints for section repainting or LoRA personalization, keep source audio and edit ranges |
| Suno | separate style descriptors from section-tagged lyrics, state vocal delivery and hook placement | compare a stripped arrangement against full chorus, record exact model and settings |
| Udio | describe the scene, genre, rhythm section and vocal texture, separate custom words when supported | audition section boundaries, check continuity before extending |

For a running local or authorized official API, inspect its schema, validate limits, quote costs under the skill policy, submit the agreed batch once, record job IDs, poll with timeout and save results to fresh media paths. On ambiguous timeout check the job before any retry. With no connector give copy-ready fields and import returned takes. Match playback level, hide provider names and compare hook recall, diction, emotion, artifacts and fit. Record timestamped observations. Wait for owner demo selection.

## Mix and master

Work on copies. If only a stereo source exists, prefer original stems. When an installed separator is available, check its model license and local weights first. For Demucs use a fresh output root with demucs -o media/stems-v1 INPUT. Check bleed, vocal tails, alignment and summed residual before using separated parts.

Start with faders, pan and mono. Identify masking by muting a competing part before subtractive EQ. Adjust compression attack against transients and release against groove. Automate phrases before limiting. Compare reverb decay to gaps. Inspect clipping, sibilance, clicks, pumping, stereo collapse, sub buildup and abrupt cuts on headphones and a small speaker. Compare album transitions at matched level and again at delivery gain.

With FFmpeg installed, substitute verified paths and use subprocess argument arrays. Inspect each output and retain reports privately.

- Format and duration: ffprobe -v error -show_streams -show_format -of json INPUT
- Loudness and peak: ffmpeg -hide_banner -i INPUT -af ebur128=peak=true -f null -
- Silence candidates: ffmpeg -i INPUT -af silencedetect=n=-50dB:d=0.5 -f null -
- Dynamic and channel statistics: ffmpeg -i INPUT -af astats -f null -
- Audition a measured gain correction: ffmpeg -n -i INPUT -af volume=-2dB -c:a pcm_f32le media/gain-v1.wav
- For aligned stereo stems, trial a balance with ffmpeg -n -i VOICE -i BAND -filter_complex "[0:a][1:a]amix=inputs=2:weights='1 0.7':normalize=0" -c:a pcm_f32le media/mix-v1.wav

Use available analyzers for beat grid, key and spectrum. Check half-time errors, relative minor and modulations by ear. For loudness processing use measured two-pass loudnorm against the actual delivery specification, remeasure true peak and listen for gain swings. Export from the lossless source to the required codec, sample rate and depth, dithering once when reducing integer depth. Check decoded output, duration, fades and channel order. No universal streaming target. Record measurements, tool versions, unresolved listening issues and owner A/B decision in QC. Register a new master only against its approved demo.
