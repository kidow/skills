# Visual direction, sprites, and models

For pixel-based work, use the [pixel art directory](../pixel-art/index.md) to select only the relevant production and verification steps.

Test a representative scene at actual display size. Document asset provenance, license, attribution, and any placeholder to replace.

- **Pixel art direction** — [Pixel Atlas](https://pixelatlas.org/en/) offers 16×16 sprite references and interactive examples of outlines, palette changes, and scaling. Compare two treatments of an original pickup against the busiest background at gameplay size. Check whether the player can distinguish it from scenery without relying on hue.

- **Sprite animation** — [LibreSprite](https://libresprite.github.io/) supports [onion skinning and real-time previews](https://github.com/LibreSprite/LibreSprite). Inspect adjacent frames for foot sliding or pivot drift, then replay the loop in the engine at the intended speed. Check that the visible contact frame matches the gameplay event and sound.

- **Low-poly 3D prototypes** — [Polyfork](https://polyfork.dev/) offers low-poly models and export formats including GLB. Test one representative prop before adopting a set. Check scale against the player, pivot, collision bounds, and material appearance. Profile a typical scene with repeated instances on the target device.
