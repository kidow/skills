# Characters and modular sprites

## Original production first

Start new pixel characters, NPCs and enemies with the [local Microsprite workflow](microsprite.md). Preserve existing editable sources and pipelines. Establish motion with the [animation guide](animation.md) before multiplying directions or skins.

Block a readable neutral silhouette with integer coordinates. Separate indexed body, clothing, hair, accessories and shadows. Define frame size, feet, hand and attachment anchors, drawing order per facing and identifiers for compatible poses. Preserve an asymmetric detail across direction changes. Mirror only approved symmetric parts.

Prototype idle and one interaction before generating variants. Render every layer independently and the final stack. For each action and direction, check missing cels, clipping during overlap, gaps at joints and changes in height caused by trimming. Validate new gear on the widest and narrowest poses. Keep transparent padding out of collision calculations.

## Tool choices

- [Pixelorama](https://github.com/Orama-Interactive/Pixelorama) supports layered source edits and timeline work. Its CLI automates exports. Use code to construct original masks or frames when drawing operations are unavailable through the CLI.
- [pixel-art-codex](https://github.com/thinkbreakdigital/pixel-art-codex) is an experimental Python reference for integer geometry, palette constraints and validation. It supplies primitives rather than a finished character library. Review the source and test a tiny asset before adoption.
- [pixel-sprite-generator](https://github.com/zfedoran/pixel-sprite-generator) is a legacy JavaScript reference for mask-based procedural variations. Try a silhouette family for small creatures. Preserve the chosen output and record randomness. Do not assume a coherent directional animation follows from one generated pose.
- [Universal LPC](https://github.com/LiberatedPixelCup/Universal-LPC-Spritesheet-Character-Generator) offers [interactive assembly](https://liberatedpixelcup.github.io/Universal-LPC-Spritesheet-Character-Generator/). Check the generator's licensing and attribution section and each selected component in CREDITS.csv. Export credits with the exact selection. Follow the [asset approval rule](index.md) before adopting encumbered layers. A composite can combine several authors and licenses.
- [Sprute](https://github.com/sprited-ai/sprute) is an optional experimental CLI for eight-direction sprites. Its README reports CUDA testing. Verify hardware, weights, licenses, download size and matching templates before use. Do not promise support on other GPUs or imply that the code license covers model output.

## Acceptance exercise

For four directions, three walk frames and two costumes expect 24 composed walk cells if all directions are authored. Verify the expected manifest including any deliberate reuse. Hold the same frame index across costumes and compare feet and face anchors. Then inspect [motion](animation.md) in the scene. A static contact sheet alone cannot confirm gait.
