# PC support and release evidence

Use [PCGamingWiki's article structure](https://www.pcgamingwiki.com/wiki/Sample_article) to discover questions, then verify each claim on the project build. Compare an actual [game entry](https://www.pcgamingwiki.com/wiki/Stardew_Valley) to see where launch settings, files and storefronts can differ. Reuse the existing [coverage matrix](../testing/compatibility.md).

| Area | Inspect in a packaged build |
|---|---|
| Distribution | Edition, store, OS, runtime dependencies, install, upgrade, offline launch, account and overlay requirements |
| Display | Window mode, monitor changes, DPI, ultrawide gameplay versus cutscenes, safe UI, HDR, refresh, frame cap, pacing and [display recovery](../settings/display.md) |
| Input | Mouse menus, keyboard-only and controller-only completion, simultaneous input, remaps, prompts, hot swap, disconnect and handheld navigation |
| Audio and language | Output switching, channel mix, focus loss, separate interface, subtitle and voice coverage per locale, missing glyphs and fallback |
| Multiplayer | Local player ownership, connectivity, reconnect, cross-play and version mismatch where offered |
| Persistence | Settings, saves, logs, crash output, platform sync scope, offline edits, conflicts, backup, restore and migration |

Record feature, OS/store/device, build, status, evidence and limitation. Use Verified only for an observed pass on that build. Partial means a named limitation. Failed means a reproduced defect. Unsupported is a deliberate exclusion. Unknown covers missing evidence. Keep substitution results distinct. Recheck changed rows when the build changes.

For Game Data show path templates by OS and store, purpose, sync scope and recovery. Use placeholders for home directories and accounts. Never collect the files themselves. Verify with disposable profiles. Cross-check actual save and settings paths separately. Test restoring a copy with cloud behavior understood before suggesting a fix. Link failures to [support cases](../live-ops/troubleshooting.md).
