# Source game assets

Choose according to the active genre, approved style and missing deliverable. Combine each relevant catalog with a fresh search. Compare the exact free file, tier and license at the creator's page. Record date, query, alternatives and decision. If unavailable, disclose the research gap. Skip unrelated providers.

- [Pixel art](catalogs/pixel-art.md), [characters](catalogs/characters.md), [environments](catalogs/environments.md)
- [3D models](catalogs/models-3d.md), [animation and effects](catalogs/animations.md), [textures](catalogs/textures.md)
- [UI and icons](catalogs/ui-icons.md), [sound effects](catalogs/sound-effects.md), [music](catalogs/music.md)

Apply [distribution checks](distribution.md) to each adoption. Existing oga records remain readable. Use provenance for new records from all providers. On the next rights review migrate legacy records with their original evidence, verify new flags and rerun review. Never keep both keys.

Include [OpenGameArt](opengameart.md) when relevant. Keep original work and verified CC0 first. Compare alternatives against [Earshot effects and wordless reactions](../audio/game-sfx.md) or [Mirli spoken dialogue](../audio/character-voices.md) as appropriate. Preserve existing approved assets and record their actual sources. Ask one question at a time if the decision changes the game.

## Shortlist

For missing 2D, 3D, UI or audio assets, compare relevant [GameDev Market free listings](gamedev-market.md) alongside other sources. Prioritize approved reuse, original work and verified CC0. Record the public search, exact free-tier coverage and gaps in the existing sourcing review even when no pack fits. Seek approval before downloading a specific pack through an existing account. A paid upgrade requires its own spending decision.

For Godot, compare the [engine catalog](catalogs/godot.md) with the category sources above. Follow [Godot import review](../engines/godot-imports.md) for assets, runnable code and game systems. The documented low-risk code exception below applies only to qualifying Godot imports.

For new 3D work compare [Sketchfab](sketchfab.md) against direct production. Store the model page and comparison in the same shortlist. Preserve the standard provenance fields on adoption.

Keep only credible comparisons in docs/game/asset-candidates.json. Use an array, for example

    [
      {
        "name": "Kenney UI Pack", "provider": "OpenGameArt",
        "url": "https://opengameart.org/content/ui-pack",
        "reason": "Compare slider thumb visibility at the smallest menu size."
      }
    ]

Optional author, license, checked and original fields show preliminary findings and a permitted local preview. Use canonical HTTPS submission links without query strings. Keep downloads outside shipping and review folders. A listing is enough when reuse is unclear. The shortlist creates no obligations in the development checklist. Never mark a candidate as a planned deliverable.

## Adopt

After [license review](license-review.md), the agent may choose a new verified CC0 asset within the approved style and production method. Obtain explicit approval before replacing existing assets, changing the production method or adopting material with obligations, except for the [delegated Godot code review](../engines/godot-imports.md#notice-only-code). Preserve originals. Record each adopted output in docs/game/asset-library.json, register its source in review.json and remove its candidate entry. Retain unselected options only while still useful.

Example entry inside the existing library array. Replace sample values with findings from the actual download and game.

    {
      "name": "Menu slider",
      "source": "ui/slider.png",
      "category": "UI",
      "provenance": {
        "provider": "OpenGameArt",
        "modification": true,
        "modified": true,
        "redistribution": true,
        "public_repository": true,
        "attribution": false,
        "url": "https://opengameart.org/content/ui-pack",
        "author": "Kenney",
        "license": "CC0-1.0",
        "checked": "2026-01-15",
        "commercial": true,
        "original": "provenance/ui/slider.png",
        "notice": "provenance/ui/terms.txt",
        "credit": "UI Pack by Kenney, CC0 1.0, https://opengameart.org/content/ui-pack",
        "changes": "Recolored focus state and preserved border width",
        "style": "Matches approved settings controls at 1x and 2x",
        "used_in": "Settings > Audio > Master volume"
      }
    }

For other licenses record obligations and approval or the applicable Godot notice review. Follow the [distribution fields](distribution.md) for credit and private storage evidence. Record exact terms and review dates for each component in mixed packs. Use a combined license label unless all components are verified CC0.

Run [review-sync and dashboard](../../scripts/usage.md#agent-managed-consistency-checks) after updating inputs. Inspect the local original and derivative in Asset Library and complete [style review](style-integration.md). Every adopted source gets one required row, including a missing file or an already planned deliverable. Changes to recorded metadata, original, notice, credits or output reopen review. Reconcile shipped assets against this inventory before release. Automation cannot discover undeclared imports, establish ownership or verify the substance of a decision.
