# Shared game icons

Use for games with gameplay symbols. Keep design-system.json and asset-library.json under docs/game as the only family and item records. Do not create an extra approval gate for games without icons.

## Plan by meaning

Inventory visible actions, stats, resources, status effects, skills, equipment, map markers, achievements and multiplayer pings from actual screens. Map each meaning to a stable ID. Reuse one record across screens and list its uses. Flag ambiguous silhouettes and conflicting meanings. Record required coverage and missing states in the existing UI review. Only mark owner-designated future assets planned.

Compare approved art, original work and verified CC0 with [Game-icons.net](https://game-icons.net/) for gameplay symbols. Search by action and silhouette, compare related authors and tags, and retain only worthwhile candidates in the [shortlist](sourcing.md). Preserve existing control glyph conventions. Use [Studio](https://game-icons.net/studio.html) for SVG or PNG experiments with backgrounds, color and badges. Keep editable originals separate. Do not inline downloaded SVG markup into the dashboard.

## Approve once per family

During existing UI approval show representative common, dense and stateful icons on real backgrounds plus the exact proposed credit format. Agree on grid, padding, silhouette, stroke, palette, frame, badge anchor, minimum size and state cues. Encode these in the reference and current text of a components rule of kind sample, e.g. icons.combat. Include evidence, observed result and a credit_approval string identifying the owner's decision for the family and licence. Follow [normal review](../design-system/index.md) for the reviewed stamp. Avoid linking the rule's asset field back to an icon that depends on that rule. Use a separate comparison sheet as evidence.

Once approved, add matching CC BY icons automatically under the same style, terms and credit method. Reuse credit_approval as provenance.approval. Ask before changing terms, style, credit method or replacing existing approved work. Never infer permission from visual similarity alone.

## Register and test

Add an Asset Library row with category Icons and this nested icon object. Paths are project-relative. Add standard provenance for third-party art. Omit parent for original designs and record named state images only when applicable.

```json
{
  "name": "Fire strike",
  "category": "Icons",
  "source": "art/icons/fire-strike.png",
  "icon": {
    "id": "skill.fire-strike",
    "purpose": "Skill",
    "parent": "weapon.sword + element.fire",
    "rule": "icons.combat",
    "used_in": "Combat HUD and skill tree",
    "states": {"locked": "art/icons/fire-locked.png", "disabled": "art/icons/fire-disabled.png"},
    "observed": "At 24px the flame remains distinct and the lock reads in grayscale."
  }
}
```

- Include sources in review groups. Use one default image per entry. Design System shows a shared gallery, while Asset Library adds purpose, provider, source and review details. Size strips simulate 16, 24, 32, 48 and 64 CSS pixels. Check actual engine scale, clipping, atlas bleed, contrast, light and dark scene backgrounds and rapid recognition without color. Differentiate selected, unavailable, locked, rarity and cooldown through shape, overlays or labels. Record actual observations and proof. Resolve duplicate IDs, identical files and missing state paths. Recheck changed states, rule or source.
- For pixel games, convert at actual target size first. Compare beside existing sprites and HUD with nearest sampling at integer scale. If it clashes, draw directly on the approved grid. Preserve attribution when adapting the original.
- Keep a vector master where useful. Check engine SVG support or import correctly sized PNGs. For optional offline batch processing use Pillow and transparent monochrome PNG masks. From the scripts directory run `python3 icon_export.py /path/to/new-output /path/to/sword.png /path/to/bow.png --color "#F1D391" --badge /path/to/fire.png`. Omit the badge for base exports. Add `--pixel` for nearest sampling. The helper normalizes visible bounds to 75% of each tile, tints the alpha mask and places an optional badge at bottom right. Inspect collisions and optical balance before import. It discards internal color detail. Never run on opaque or multicolor artwork.

## Rights and credits

Check the individual icon page, [FAQ](https://game-icons.net/faq.html) and [CC BY 3.0 terms](https://creativecommons.org/licenses/by/3.0/) at adoption. Use provider Game-icons.net and the canonical icon page URL. Unless clearly documented otherwise, verify CC-BY-3.0 and required attribution. Do not infer CC0 from a public domain label. Preserve licence evidence and applicable notices. Do not impose conflicting restrictions on the licensed artwork.

Use the [distribution fields](distribution.md). Include the supplied title, exact author, icon page URL, https://creativecommons.org/licenses/by/3.0/ and modification description in credit. Maintain separate source records and credit lines for all licensed base and badge components. Include each in the shipped credits reachable from the menu. Compare the generated draft to actual shipped text and record the check. The draft alone is insufficient. Confirm original-versus-edited appearance locally and inspect the result in play.
