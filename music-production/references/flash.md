# ACE Music v1 Flash

Default for new AI demos. Preserve a requested provider or existing project workflow. Use [Studio](studio.md) for writing, recording and review. For ACE-Step 1.5 Custom Mode requests follow [its own format](../ace-step.md).

## Build the prompt

Reuse the brief. If the vocal choice is unresolved and changes the result, ask one question. Keep explanations in the user's language. Preserve supplied words unless editing was requested.

- Caption (required). Prefer one or two concrete English sentences unless requested otherwise. Describe genre and groove, voice or instrumental, lead instruments, emotional change and production. Translate references into audible traits. Use the [sound glossary](../REFERENCE.md#sound-glossary) for listening choices.
- Lyrics. Use the song's language, one singable line per phrase, with section tags such as [Verse] and [Chorus]. For vocals include actual words. If missing, write them when requested or ask for lyrics or permission to draft. Empty or tag-only lyrics produce an instrumental. For instrumental work say instrumental in the caption and leave lyrics empty.
- Keep caption and lyrics together within 4,096 characters. Shorten the caption first. Never truncate supplied lyrics silently. Match sections to the intended duration.
- Controls. Omit unspecified values so the planner can infer them. Duration in seconds is capped at 600 and the actual track may end earlier. Tempo in a caption is a hint. For fixed values use the API or web controls bpm, keyscale and timesignature (beats per bar, e.g. 4). Do not transfer ACE-Step's Params block, instrumental switch or 240-second cap.

For prompt-only output return a single JSON object suitable for the Flash session endpoint unless another format is requested. Keep a proposed title outside the request body. Example of a short vocal sketch:

```json
{
  "caption": "Korean city pop, close soft alto over syncopated electric piano and muted guitar. The chorus opens into wide vocal doubles over a walking bass.",
  "lyrics": "[Verse]\n막차가 떠난 뒤에\n네 자리에 가방을 놓고\n\n[Chorus]\n한 정거장만 더\n너를 데려다줄게",
  "duration": 30,
  "bpm": 104,
  "timesignature": 4,
  "abc": true
}
```

## Select a generation path

1. For a fresh take allow a free plan. For editable melody and chords choose --abc or abc=true. For an approved score use --score with an ABC file or send its text in score instead of abc. Check the score's tempo, key and meter for conflicts. MIDI and MusicXML from [the listening lab](../scripts/usage.md) are not ABC inputs.
2. Inspect acemusic run --help and the configured backend before rendering. Follow the skill's consent and cost rules. Do not install weights, upload recordings or switch providers implicitly. If unavailable, provide the prompt and explain the missing prerequisite.
3. Run from the artist project with unused output names. These are alternative examples. The second assumes a reviewed ABC revision and a UTF-8 lyric file. To compare arrangements keep vocal content and the approved score constant.

```sh
acemusic run "Instrumental city pop, muted guitar and electric piano, warm bass" --duration 90 --seed 42 --abc --score-output media/theme-v1.abc -o media/theme-v1.flac
acemusic run "Korean city pop, soft alto, muted guitar and electric piano" --lyrics-file tracks/theme-lyrics.txt --score media/theme-reviewed.abc --seed 42 -o media/theme-v2.flac
```

For live audition run interactively without file redirection or use the local player. Check the opening early and review the entire rendered take before approval. Inspect the plan with acemusic show ID --json. Export the score as ABC for future generation or use --score-format midi or musicxml with a matching output path for DAW or notation review.

## Local HTTP alternative

Use the configured trusted service. POST /api/sessions once with the JSON fields above. Record the returned id. Poll GET /api/sessions/{id} with a deadline, stop on errors and inspect the existing session before retrying. For incremental progress read GET /api/sessions/{id}/events?since=N using the last seen event index. On complete save GET /api/sessions/{id}/flac to a fresh local file. Never pass a local path as score text.

## Review and handoff

Compare two seeds for variety only within approved generation limits. For controlled edits keep weights, backend, precision, concurrency and seed stable. Compare actual phrasing, lyric omissions, Korean consonants and breaths, hook retention, transitions and ending. A score guides the performance, so verify it by ear. Log the session ID, model revision, settings, prompt and score paths, measured duration and listening feedback. Register the chosen file with [music version demo](../scripts/usage.md) and wait for owner listening approval. Preserve earlier takes. For a narrow audio repair consider ACE-Step 1.5 repaint on a copy, then compare both boundaries.

Official references: [Prompting](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/PROMPTING.md) · [CLI](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/CLI.md) · [HTTP API](https://github.com/ACE-Music/ACE-Music-V1-Flash/blob/main/docs/API.md)
