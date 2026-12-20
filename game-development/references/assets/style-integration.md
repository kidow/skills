# Compare imported assets in play

Keep the original unchanged outside shipped folders. Compare original, proposed adaptation and approved family reference under the same game conditions. If no baseline exists, use the existing representative scene approval first. For an existing asset, show a separate replacement candidate and wait for approval before applying it.

| Family | Test in the target build |
| --- | --- |
| Pixel characters and animation | Check native scale, outline weight, palette, foot anchor, directions, timing, hit frame and equipment seams during a full loop. |
| Tiles and backgrounds | Place a small room with corners and transitions. Scroll at game speed and check seams, parallax, light direction and collision alignment. |
| VFX and UI | Compare feedback under overlapping hits and low contrast. Test all focus states, smallest viewport, readable labels and scaling borders. |
| 3D models and materials | Compare real units, pivot, normals, UV density, material response, silhouette, collision and runtime cost in the game camera. |
| Audio | Level-match against the approved cue. Check repeated triggers, loop seams, clipping, priority and dialogue masking in the actual mix. |

Use the existing review checks and proof files for each applicable test. Record where the asset appears and the observed result. Fix deviations in new work and retest. Preserve unresolved differences as open checks. Reuse accepted results only while the file, rights and relevant references remain valid.
