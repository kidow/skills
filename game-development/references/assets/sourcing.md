# Source game assets

For each new project and new asset family, check the [catalog and current search results](opengameart.md) against the approved brief. Keep original work and verified CC0 first. Preserve the chosen production method, including Mirli for sound effects and voices. Compare relevant alternatives with the existing baseline. Ask one question at a time if the decision changes the game.

## Shortlist

Keep only credible comparisons in docs/game/asset-candidates.json. Use an array, for example

    [
      {
        "name": "Kenney UI Pack",
        "url": "https://opengameart.org/content/ui-pack",
        "reason": "Compare slider thumb visibility at the smallest menu size."
      }
    ]

Optional author, license, checked and original fields show preliminary findings and a permitted local preview. Use canonical HTTPS submission links without query strings. Keep downloads outside shipping and review folders. A listing is enough when reuse is unclear. The shortlist creates no obligations in the development checklist. Never mark a candidate as a planned deliverable.

## Adopt

After [license review](license-review.md), the agent may choose a new verified CC0 asset within the approved style and production method. Obtain explicit approval before replacing existing assets, changing the production method or adopting material with obligations. Preserve originals. Record each adopted output in docs/game/asset-library.json, register its source in review.json and remove its candidate entry. Retain unselected options only while still useful.

Example entry inside the existing library array. Replace sample values with findings from the actual download and game.

    {
      "name": "Menu slider",
      "source": "ui/slider.png",
      "category": "UI",
      "oga": {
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

For any other license add obligations (specific conditions and fulfillment), approval (actual owner decision reference) and credits (project-relative path to the distributed notice or credit file). Set commercial true only after verifying commercial clearance. Record the exact version and the local review date. For mixed inputs preserve per-component terms, authors and permissions in the notice, review all obligations and use a combined label unless every component is verified CC0. Never bundle private review notes with public credits.

Run [review-sync and dashboard](../../scripts/usage.md#agent-managed-consistency-checks) after updating inputs. Inspect the local original and derivative in Asset Library and complete [style review](style-integration.md). Every adopted source gets one required row, including a missing file or an already planned deliverable. Changes to recorded metadata, original, notice, credits or output reopen review. Reconcile shipped assets against this inventory before release. Automation cannot discover undeclared imports, establish ownership or verify the substance of a decision.
