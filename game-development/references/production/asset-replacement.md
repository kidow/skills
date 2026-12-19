# Replace presentation without changing rules

Keep the functional proxy switchable until the candidate passes. Define stable inputs and outputs before replacing a sprite, mesh, sound or UI control.

| Handoff | Preserve | Test |
| --- | --- | --- |
| Drawing to sprite or mesh | Scale, silhouette, pivot, handedness and negative space | Overlay reference, inspect opposite side and compare at native scale |
| Visual to runtime | Units, parent transform, collision, clearance and hit area | Toggle proxy and candidate at the same tick. Replay both directions |
| Character to object | Grip, contact frame, release and cancellation | Compare the plain rig and equipped model from each side |
| Game event to audio | Event identity, priority, onset and silent reset | Count effects for one success, miss and interruption |
| UI skin to input | Focus order, action ID, touch bounds and disabled state | Replay keyboard, pointer and controller paths |

Example: rotate a door panel and its collision around one hinge. Proximity only offers interaction. Sweep the moving panel or test intermediate steps against the player. Emit the latch once at physical closure. Verify that art changes cannot move the hinge, trap the player or fire extra audio.

Preserve approved originals. Follow [consistency rules](consistency.md) for existing asset changes. Replay the [same alternatives](../testing/alternative-actions.md) with art on and off. Record differences in interaction, performance and [camera views](../quality/camera-review.md) before retiring the proxy.
