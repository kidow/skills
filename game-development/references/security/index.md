# Game security

Identify the assets at risk, who can change them, which system accepts each decision and what a failure costs the player. Start with a short scope rationale in [Security](../../scripts/usage.md#security). Use existing delivery and multiplayer facts. Inspect actual code, SDKs, export settings and store plans before choosing additional features. Never assume an empty feature list means the review happened.

## Pick the applicable review

These levels prioritize work inside this skill. They are not certifications. Combine every active feature even if one determines the level.

| Level | Trigger | Review |
| --- | --- | --- |
| 1 | All games | [Single player and local](single-player.md), [save data](save-data.md), [dependencies and exports](dependencies.md), [privacy](privacy.md) and [incident response](incident-response.md). No default anti-cheat for personal offline progress. |
| 2 | Connected services | [Identity and sessions](authentication.md), sync ownership, isolation and recovery. |
| 3 | Shared play, user content, social features or public records | [Multiplayer](multiplayer.md), [competitive integrity](anti-cheat.md), [mods and UGC](mods-and-ugc.md). Include offline imports. |
| 4 | Competitive outcomes, shared economy or real purchases | Independent decisions for consequential results, [economy](economy.md), [purchases](purchases.md) and incident rehearsal. |

Use existing platform protection first. For Steam prefer low recurring costs and explain the limits of player hosting. Ask one question at a time before changing gameplay, introducing paid infrastructure, adding invasive monitoring or making consequential player sanctions. Do not request approval again for decisions already made.

## Apply target-specific checks

- [Steam](platforms/steam.md), [web](platforms/web.md), [Android](platforms/android.md), [Apple mobile](platforms/ios.md), [consoles](platforms/consoles.md). Combine platform guides for cross-play. Use [distribution checks](../delivery/builds.md) for other native targets.
- [Godot](engines/godot.md), [Unity](engines/unity.md), [Unreal Engine](engines/unreal.md). For other engines identify equivalent serialization, networking and export boundaries.

## Run and record

The agent runs reviewed local tools automatically. Ask only before a new installation, external transmission of project information or a cost. Keep independent local checks running while waiting. Apply the [execution procedure](testing/automated-checks.md#automatic-local-execution) to each change and release candidate. Keep dashboard rendering read-only.

For each change run [relevant local checks](testing/automated-checks.md) and a short real-play regression. For example a save reader change needs input rejection and recovery tests. A store change needs legitimate purchase, retry and cancellation cases. A new plugin needs dependency and export review. Track shared inputs on all affected rows. Revisit scope when adding capabilities. At each candidate repeat the [full release review](testing/release-review.md). Keep evidence local, concise and free of sensitive data.
