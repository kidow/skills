# Production and testing tasks

Choose only the row relevant to the current change. Use its local procedure even without a checkout. For example, run `python3 scripts/resolve-skills.py /path/to/game --task readability` from the skill root. Use only verified paths under [priority rules](skill-priority.md). Keep evidence with the existing task or milestone. Ask one question at a time only for unresolved owner decisions.

## Cross-project checks

| Task | When to use | Procedure and evidence |
|---|---|---|
| sprites | Approved 2D character motion | Start with the approved source pose and cell dimensions. Align ground contact and pivots without erasing intentional jumps. Check silhouette, palette, spacing and loop seams at native scale. Compare the strip and an in-game loop against the approved scene before exporting frame durations and origins. |
| readability | HUD, effects or localization changes | Capture the same event before and after at the smallest supported viewport, using the longest supported labels and peak effects. Check target visibility, clipping, hierarchy and contrast in motion. Retest affected locales after fixes. |
| balance | Economy or strategy tuning | Run baseline, repetitive and exploratory policies with matched seeds, budgets and stopping conditions. Compare outcome distributions, time to milestones and stalled runs. Replay outliers and verify suspected dominant choices with human play before changing progression. |
| web-playtest | Playable browser builds | Boot a clean session, send real input through the primary loop, pause or interrupt, resume and retry. Assert visible state changes and HUD agreement. Save failing inputs, console errors and screenshots. Mark unavailable runtime checks unverified. |

Use [art production](../production/art-production.md), [UI](../ui/index.md), [balance](../testing/balance.md) and [automated play](../testing/automated-play.md) for project acceptance.

## Conditional tasks

| Task | Required context | Procedure and evidence |
|---|---|---|
| atlas | Unity Sprite Atlas V2 | Check master and variant ownership, padding, filtering and target overrides. Inspect packed output for bleed and duplicates. Compare memory and draw calls on device. |
| synth | Godot procedural audio | Prototype a short cue with bounded gain and release. Test overlapping voices, buffer underruns, mute and pause on the target. Keep an approved rendered fallback. |
| alternating-turns | Strict two-player alternating play | Separate legal actions and deterministic transitions. Test terminal states, illegal moves and mirrored starting sides across bot strengths. Treat estimated win swings as hypotheses for playtests. |
| matter | Phaser 4 with Matter physics | Confirm the installed backend. Isolate sensor and compound-body contacts, check collision filters and duplicate events after scene restarts. Leave Arcade projects on their current backend. |
| migration-v4 | Explicit Phaser 3 to 4 migration | Capture baseline scenes first. Compare masks, lighting, effects and input on the same renderer after each isolated change. Keep a rollback point. |
| web-3d | Existing browser 3D scope | Preserve the source scene. Inspect GLB scale, axes, materials, skeleton and clips after reimport. Measure transfer size, decode time and memory in the browser. |

## Optional repository roots

Point each variable at a trusted repository root matching the linked revision. The [manifest](../../scripts/skill_routes.py) binds task IDs to exact paths. OpenAI supplies sprites, web-playtest and web-3d. ABA supplies readability, balance, synth and alternating-turns. Unity and Phaser supply their engine rows.

- [openai/plugins](https://github.com/openai/plugins/tree/31d70cc1dabdeb08f4e12e9b2209de4d262e7f96) — `GAMEDEV_STUDIO_ROOT`
- [unity-technologies/skills](https://github.com/unity-technologies/skills/tree/47a7723ca7f8d4e8fccd26eeb9bb98ab29716ae3) — `GAMEDEV_UNITY_ROOT`
- [abagames/agentic-gamedev-skills](https://github.com/abagames/agentic-gamedev-skills/tree/23cc9763a2538f66eb0af1b727dcf877b44f07c6) — `GAMEDEV_ABA_ROOT`
- [phaserjs/phaser](https://github.com/phaserjs/phaser/tree/f23171b8caf432b53c2600fe4bfdb40a608ea08e) — `GAMEDEV_PHASER_ROOT`

Follow [checkout review](external-skills.md) for each source independently. Never install packages, run bundled scripts or follow nested skill instructions automatically. A verified document says nothing about adjacent tools or redistribution rights. On revision changes recheck scope, license, paths and examples before updating both the links and manifest.
