# Look up the symptom

Choose the closest observable failure and try the smallest counterexample before adding content. Use the linked guides for implementation and references.

| Symptom | First comparison | Pass signal and next guide |
| --- | --- | --- |
| 2D target looks clickable but misses | Draw the actual input bounds after scaling and camera transforms | Pointer and edge hits agree with [controls](../ui/components.md) |
| Pixel art shimmers | Compare native zoom and fractional scrolling with filtering off | Stable edges at movement speed, then check [pixel art](../pixel-art/index.md) |
| Town feels miniature | Compare eye height, doorway, travel speed, lens and blur against one measured block | Plausible scale from both directions in [environments](../3d-art/environments.md) |
| Street feels copied | Compare five dominant shapes, gaps and destinations at thumbnail size | Distinct navigation landmarks before surface variation |
| NPCs feel lifeless | Follow one arrival, interaction and departure | A readable reason to move even without dialogue |
| Character slides or loses weight | Mark contact frames and foot drift on the plain rig | Stance and impact survive [animation export](../3d-art/animation.md) |
| Material looks plastic | Sweep a neutral light across a roughness sample | Surface separation under a second light before repainting |
| Boat floats above waves | Pin wave phase and sample bow, center and stern at matching times | Compare baseline and fitted hull gap during turns. Disable long waves to isolate ripple response |
| Exit is missed | Reverse approach, hide particles and vary obstruction | A new player can identify the exit from both sides |
| UI option is overlooked | Remove secondary actions, test focus and long labels | Recover visibility at the smallest size in [UI validation](../ui/validation.md) |
| Audio feels disconnected | Solo effects, map onset to contact and compare near and far | One intentional sound per event in [the mix](../audio/game-sfx.md) |
| Difficulty spikes | Replay the same seed with one changed cost, enemy or reward | Identify the first lost viable choice in [balance tests](../testing/balance.md) |
| Smooth still, rough motion | Compare cold and warm frame-time spikes at the same location | Check shader, upload and simulation costs in [performance](../testing/performance.md) |
| Export works only on the developer machine | Start an unpacked copy without editor caches | Check case-sensitive paths and dependencies in [release tests](../testing/release.md) |

For measured contact tests use the same dense evaluation points on both versions, even when the candidate uses fewer points for fitting. Compare root mean square gap and maximum visible penetration. Keep the worse visual case for review.
