# Pixel art production

For sound effects, include a [paired Earshot and Jsfxr audition](../audio/jsfxr.md) in the initial review. Keep the visual and sound decisions independent.

Enter here for pixel-based characters, tiles, backgrounds, animation or effects. For a narrow edit use the matching task below and its adjacent checks. Keep the current project's conventions. Do not install a tool or load every guide just because it is listed.

## Direction and approval

1. Inspect existing sources and the [consistency record](../production/consistency.md). For an open direction research [Lospec](lospec.md) and original options. Bundle one ordered palette and representative scene into each of the four existing art directions for [joint approval](palette-selection.md). Lock the selected [grid and style](art-direction.md) and [palette](palette.md) provisionally.
2. Include a short playable or recorded composite in the existing initial art approval set alongside the representative frame and family samples. Show a characteristic action over actual tiles and layered scenery, an effect and recovery at game speed and target scale. Use only applicable families. In a game without actors, animate the main interactable instead.
3. Show both native pixels and intended display size. Label editor previews and untested runtime behavior. If motion cannot be shown, leave the affected approval open. Ask for the initial set together. Reuse the approved clip and rules across batches. Return only for a baseline change or an unresolved conflict. Preserve separate layout, typography, map and UI interaction approvals.
4. [Validate each export](validation.md) and [engine import](engine-integration.md). Keep the source, recipe, evidence and rights alongside existing asset records. Never infer runtime success from an editor preview.

Record the [numeric specification](specification.md) in the existing art record. For generated images use [source generation](ai-generation.md), then [grid recovery](grid-recovery.md) only if needed. For runtime problems isolate [lighting](lighting.md) from [camera and scaling](rendering.md). Use [sprite stacking](sprite-stacking.md) only for approved layered volume work.

Further reading: [Mopan's eight principles](https://mopan.ai/blog/how-to-make-real-pixel-art-games-with-ai). Treat example sizes, color counts and frame counts as project choices.

## Choose the smallest production path

Prefer reproducible code or CLI work that the agent can render, inspect and revise. Pair it with an editable GUI source for precision work. Start with one representative asset. Check current upstream maintenance, platform support, license and actual output before adopting a dependency. A reference is not an installed tool.

| Need | First path | Alternative |
|---|---|---|
| [Character families](characters.md) | [Local Microsprite projects and sheets](microsprite.md) for new actors | Preserve existing tools, source formats and approvals |
| [Tiles and maps](tilesets.md) | Choose LDtk, Tiled or native authoring by gameplay | Pixelorama tile art and map previews |
| [Backgrounds](environments.md) | Seeded layers and authored silhouettes | Specialized shaders or painted planes |
| [Animation](animation.md) | Timed frames and repeatable sheet export | Pixelorama or LibreSprite timeline refinement |
| HUDs, panels and title screens | Evaluate [OpenFX](openfx.md) first in new pixel projects | Keep live UI in the engine and preserve established styles |
| [Effects](vfx.md) | Compare [OpenFX](openfx.md), [PixelFX](pixelfx.md) and original combat effects | Choose by silhouette, timing, integration cost and rights |

## Rights and provenance

Prioritize original sources and verified CC0 material. Distinguish editor code, bundled samples, ingredient art, fonts, models, generated output and runtime dependencies. An open tool alone establishes none of the other rights. For external art carrying attribution, share-alike or other obligations, explain affected files, distribution constraints and alternatives. Ask for owner approval before adoption, one decision at a time. Do not seek approval again for a covered use. Keep unresolved materials out of production. Follow [rights review](../compliance/review.md) for notices, modifications, costs and external uploads. Archive the exact upstream revision and credits even for public-domain inputs.
