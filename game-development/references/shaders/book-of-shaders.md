# From a gameplay cue to a shader

Use [The Book of Shaders](https://thebookofshaders.com/) by Patricio Gonzalez Vivo and Jen Lowe as a visual reference. Pick one problem below. Work out the desired behavior in game units, then implement it independently. The [book license](https://github.com/patriciogonzalezvivo/thebookofshaders/blob/master/LICENSE) restricts reuse. Link to lessons. Do not copy, port, embed or redistribute their examples or illustrations without permission. Check third-party examples separately under [shader rights](licensing.md).

## Choose one technique to start

| In-game question | Production notes | Lesson |
| --- | --- | --- |
| Which surface should hold the effect when the camera moves? | [Coordinates and uniforms](techniques/coordinates.md) | [03](https://thebookofshaders.com/03/) |
| How should a warning ramp up, hold and disappear? | [Shaping functions](techniques/shaping-functions.md) | [05](https://thebookofshaders.com/05/) |
| How can one mask express a material without changing the gameplay cue? | [Color ramps and compositing](techniques/colors.md) | [06](https://thebookofshaders.com/06/) |
| Where is the visible boundary of a shield, ring or cooldown? | [Distance fields and masks](techniques/distance-fields.md) | [07](https://thebookofshaders.com/07/) |
| How can a moving rune or sweep rotate around a stable pivot? | [Coordinate transformations](techniques/transformations.md) | [08](https://thebookofshaders.com/08/) |
| Which details repeat and which vary per tile? | [Repeating patterns](techniques/patterns.md) | [09](https://thebookofshaders.com/09/) |
| How can repeated sparks differ while a replay remains readable? | [Seeded variation](techniques/random.md) | [10](https://thebookofshaders.com/10/) |
| Does a dissolve or water surface need continuous variation? | [Coherent noise](techniques/noise.md) | [11](https://thebookofshaders.com/11/) |
| How can ice, lightning or cracked armor form distinct cells? | [Cellular noise and Voronoi](techniques/voronoi.md) | [12](https://thebookofshaders.com/12/) |
| Does an effect need detail at several scales? | [Fractal Brownian motion and domain warping](techniques/fbm.md) | [13](https://thebookofshaders.com/13/) |

Use the [glossary](https://thebookofshaders.com/glossary/) for unfamiliar functions. Keep proprietary code and assets out of hosted editors.

## Build the smallest working effect

1. Describe what the player must recognize, when, on which surface and through what camera. Identify the engine value driving it. Keep hit tests and authoritative time in the game.
2. Freeze a reproducible scene. Visualize coordinates first, then isolate the mask, variation and color response as needed. Compare compositing against both light and dark backgrounds. Try a [local study](tools/glslviewer.md) only if useful.
3. Pick a recipe and tune at gameplay scale. Record parameter bounds and behavior at extremes. Stress overlapping instances, pause, cancellation, extreme aspect ratios, motion reduction and low quality. Check readability against the approved palette in the actual engine.
4. [Choose runtime or baked delivery](tools/baking.md). Make the decision from responsiveness, quality, measured cost and memory. Compare both only for unresolved tradeoffs. Confirm changes to core presentation or gameplay with the owner first.
5. Keep before and after game captures for every registered effect. For representative, complex or problematic effects also retain the intermediate outputs that explain the result or isolate the fault. Reuse the after capture as the final stage. Avoid storing every iteration.
6. Add the [production record](../../scripts/usage.md#shader-lab) when creating or changing the effect. Keep unchanged verified records. Update the real engine evidence, dependencies and fallback before verification. Browser studies cannot establish engine performance or gameplay clarity.

## Recipes

- [Hit feedback and danger rings](recipes/combat.md)
- [Runes, shields and spell dissolves](recipes/magic.md)
- [Shore foam and cloud cover](recipes/environment.md)
- [Flashlight falloff and interference](recipes/horror.md)
- [Cooldowns and item highlights](recipes/ui.md)
- [Scene wipes and dissolves](recipes/transitions.md)
- [Palette-bound sprites and distortion](recipes/pixel-art.md)
