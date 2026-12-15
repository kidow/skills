# Buildings, kits and props

Start with a player proxy and the closest expected camera. Map the [specification](specification.md) to a small kit before adding surface detail. For rigid modules use [Sculta then Blender](procedural-modeling.md).

- Define grid spacing, connection edges, corner ownership and forward direction. Choose pivots for placement, hinges for doors and sockets for replaceable signs. Separate visual geometry, interaction points, colliders and navigation blockers.
- Build a straight segment, corner, end cap and entrance. Assemble a test corner twice, including a rotated copy. Check roofs, thresholds, trim alignment, light leaks and texture continuity from both sides.
- Use real openings for playable doors. Sweep the player and camera through entrances and stairs with representative collision. Verify closed, open and interrupted states. A facade needs only the views reachable by the player.
- Test minimum and maximum widths, roof pitches and floor counts. Keep dimensions derived from shared values. Seed cosmetic variation separately so a flower change cannot move a door. Compare a street of variants for obvious repetition.
- Split geometry at meaningful visibility boundaries. Instance repeated modules where measurements support it. Keep variant controls editable and test [runtime cost](optimization.md) with realistic copies.

Optional reference: [environment kits](https://github.com/EL4CTEO/blender-skills/tree/ab56338e2c785a959d99fbaf31424e3dbae301fd/skills/blender-environment-kits).
