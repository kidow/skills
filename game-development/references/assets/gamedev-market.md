# GameDev Market

Use the [marketplace](https://www.gamedevmarket.net/) for discovery alongside approved reuse, original production and redistributable alternatives. Prefer those alternatives when they meet the brief. Keep existing approvals for replacement, spending and changes to production methods. This workflow covers current standard Pro Licence listings. Investigate older grants or conflicting terms separately before import.

## Search before downloading

- Start with [free 2D](https://www.gamedevmarket.net/category/2d?pricing=free) for tiles, sprites, props and layered backgrounds. Use the site's free 3D, GUI or audio categories when relevant. Compare with the existing category catalog and a fresh search. If filters fail, use public product pages and disclose gaps. Never claim to have inspected a download from a listing.
- Search by gameplay job, perspective, style, resolution and required states. Compare a complete scene or action against the approved sample. Estimate the work to fill gaps, adapt the pack and maintain it versus creating the asset. Record date, search and outcome in the existing asset-origin check, including an unsuccessful search. Never require a market purchase.
- Check exact edition contents. For example, [Free Simple Pixel Tileset](https://www.gamedevmarket.net/asset/free-simple-pixel-tileset-16x16) lists 16×16 tiles and six background layers. Verify seams and parallax coverage. [Ember](https://www.gamedevmarket.net/asset/ember-action-rpg-sprite-32x48-free-version-2) distinguishes free actions from full combos. Check transitions, missing reactions and pivots. Recheck listings before relying on them.
- For UI check editable states, scaling and font rights. For models check rig, scale, material slots and texture budget. For audio check loops, cue timing, embedding and provenance. Keep existing audio defaults. Do not collect preview files or use watermarked media in the game.
- Design protagonists, mascots and other signature elements directly. Research these listings for reference only unless the owner explicitly approves an exception for that role. Never use these assets for logos or marks.

## Compare and decide

Keep only credible candidates as public metadata in `docs/game/asset-candidates.json`. Example with illustrative project observations:

```json
[
  {
    "name": "Meadow terrain",
    "provider": "GameDev Market",
    "url": "https://www.gamedevmarket.net/asset/free-simple-pixel-tileset-16x16",
    "author": "Kido",
    "tier": "free",
    "role": "supporting",
    "format": "PNG, Aseprite",
    "contents": "Ground tiles, props and six background layers",
    "gaps": "Slopes and animated water unconfirmed",
    "style": "Matches grid, compare contrast against player",
    "effort": "Estimate one day to adapt versus three to draw",
    "reason": "Test faster level iteration against the CC0 option",
    "license": "GameDev Market Pro Licence",
    "redistribution": false,
    "public_repository": false
  }
]
```

Present the public comparison, usage scope, restrictions and alternative first. Ask for adoption approval for the specific edition **before downloading**, including free prototypes. Only use an existing authorized account and official download flow. Pause for a new account connection, extra terms or spending. A free edition never authorizes a paid upgrade. If the package differs materially, stop integration and resolve that decision. Dashboard refresh is offline.

## Rights and build inspection

Read the [licence overview](https://www.gamedevmarket.net/about/licences), [terms §§4, 7 and 8](https://www.gamedevmarket.net/terms-conditions) and [credit FAQ](https://www.gamedevmarket.net/support) again at adoption. Preserve dated evidence. The standard licence permits modification and commercial use across projects within a media product. It is nonexclusive. Derivative asset rights remain with the seller. The game itself is separately owned. Check included fonts, samples, brands and third-party files. Standard credit is optional. Keep internal credit and respect additional applicable notices.

- Follow [restricted storage and restoration](distribution.md). Keep originals and adapted files private. Exclude them from public repositories, samples, editable templates, public dashboards, source maps and CI artifacts. Never expose credentials, order details or signed links.
- Verify the release export for every intended target. Inspect the package and browser network paths for standalone reusable files, extraction features and editor exports. Check that only permitted in-game use is enabled. Bundling alone proves nothing. If standalone reuse remains possible or terms are unclear, leave the check open and obtain clarification or replace the asset. Owner approval cannot override licence limits.
- Verify the imported result in the actual game against [style and interaction criteria](style-integration.md). Record observed results and the tested build. Do not treat a matching filename or dashboard status as proof of compliance.

## Adopt and verify

Move the comparison into the entry's standard [provenance](sourcing.md) in `docs/game/asset-library.json`. Remove the shortlist duplicate. Keep the canonical HTTPS product URL, author, tier (`free` or `paid`), format, contents, gaps, effort, style and role. Replace listing estimates with verified facts. Record actual coverage even if complete.

- Use `license` = `GameDev Market Pro Licence`, `redistribution` and `public_repository` = false. Complete the shared commercial, modification, credit, original, notice, obligations, alternative, approval, private_check and restore fields. Record approval before retrieval and verify licensed access on restore.
- Use `role` = `supporting` or `signature`. For signature use record `identity_approval` naming the approved exception. For paid use record `purchase_approval`. Retain no payment credentials.
- Supply `rights_review` and `export_review` as observations, with `rights_cleared` and `export_passed` true only after verification. Set `export_evidence` to a project-relative local report documenting target, build and inspection results. Keep it free of restricted content.
- Filter the Asset Library by GameDev Market. Only adopted entries create required provider rows. Refresh after changes to the edition, files, evidence or licence. Repeat affected checks before release.
