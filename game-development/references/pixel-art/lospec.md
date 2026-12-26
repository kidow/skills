# Lospec for pixel art

Use [Lospec](https://lospec.com/) to discover color systems and production techniques. When starting a new pixel art direction, search the live [Palette List](https://lospec.com/palette-list) by color count, tag and mood alongside original experiments and project references. Record the search, why a candidate fits and its limitations. If offline, use the approved local baseline, mark discovery pending and continue unrelated work. Never replace an approved palette automatically.

## Source and rights

- Distinguish the ordered color list from a contributor's example painting, sprite, tutorial files, logos, scripts and a downloadable pack. Record the creator, original link, permission evidence, applicable credits and redistribution constraints. Check the [site terms](https://lospec.com/terms-and-conditions) and [distribution workflow](../assets/distribution.md). A free download or successful API response does not settle rights.
- [Dusk Ramps 16](https://lospec.com/palette-list/dusk-ramps-16) has a creator statement on commercial use. For [Resurrect 64](https://lospec.com/palette-list/resurrect-64), look for the creator's reply about games. Check the current wording and the intended use. Never extrapolate a reply to unrelated works or source redistribution.
- Use [Gallery](https://lospec.com/gallery/) and [tutorials](https://lospec.com/pixel-art-tutorials) as references. Retain links and design observations. Produce original comparison scenes. Keep unpublished project art local. Prefer entering public swatches in [Palette Identifier](https://lospec.com/palette-identifier/) over uploading images. A perceptual match is a lead, not proof of origin.
- For background motion or rotated shapes, review [Parallaxer](https://lospec.com/parallaxer/) or [rotation algorithms](https://lospec.com/pixel-art-rotator/). Verify silhouettes and color counts again at native size. Do not send private files to external tools without permission.

## Fetch one candidate

The [official API](https://lospec.com/palettes/api) exposes a single palette by slug. Use the [local helper](../../scripts/lospec_palette.py) from the game root. Replace SKILL_DIR with the installed skill path. Choose an existing directory and a new file name.

```sh
python3 SKILL_DIR/scripts/lospec_palette.py greyt-bit docs/game/greyt-bit.json
python3 SKILL_DIR/scripts/lospec_palette.py greyt-bit docs/game/greyt-bit-v2.json --input downloads/greyt-bit.json
```

The first command requests a single public JSON file. The second reads a local API response. Confirm its provenance yourself. Both preserve palette order and repeated indices and normalize hex notation. Neither edits an existing file. Record explicit permission before adopting a candidate. Keep approved snapshots pinned. Compare any upstream change in a new file and request approval before replacing the baseline. Dashboard refresh and game startup must remain offline.
