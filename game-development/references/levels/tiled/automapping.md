# Automapping

Study the [official blueprint example](https://www.mapeditor.org/2026/07/14/focus-on-level-design-with-automapping.html) and [rules manual](https://doc.mapeditor.org/en/stable/manual/automapping/). Paint an intent layer containing the floor plan. Match neighborhoods in input layers and write floors, walls and trim to separate generated layers. Define exclusions for doors, stairs and reserved cells.

Track rule maps and rules.txt in evaluation order. Keep manual accents in protected layers. Decide how to clear obsolete generated cells. Validate one application, repeated application and deletion of a previously matched tile. Disable uncontrolled randomness when reproducibility matters. Keep the chosen editor version and before/after diff. Do not assume ordinary CLI export executes mapping rules.
