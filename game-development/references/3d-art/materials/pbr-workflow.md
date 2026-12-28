# Bake and import

Carry the approved [surface treatment](../materials.md) into a duplicate runtime mesh. Use the neutral swatch, grazing light and the real game camera. Keep UV padding safe at low mip levels and avoid overlapping unique bakes.

| Channel | Interpretation | Inspect |
| --- | --- | --- |
| Base color | Color texture, normally sRGB | No fixed sunlight, contact shadow or bloom painted into a moving surface |
| Tangent normal | Linear data, match the engine's tangent basis and green-channel convention | Rotate the light and confirm raised and recessed detail. Convert object-space maps separately. |
| Roughness | Linear data, invert only for a smoothness input | Highlights at glancing angles, packed channel index |
| Height | Linear scalar with recorded range and midpoint | Calibrate units. A normalized displacement map alone cannot restore metre-scale relief. |
| Metallic, AO, masks | Linear data or explicit constants | Mask packing, compression, alpha and mip behavior |

In Blender connect color and roughness to the matching Principled inputs. Route a tangent normal through Normal Map. For additional height feed the normal into Bump and use a measured distance. Avoid counting the same relief twice. Use true displacement only with a justified silhouette and mesh budget. Verify mesh scale, UV choice and normal orientation again after export.

Store a browser-readable local preview for each used channel. For packed channels use separate inspection previews and track the actual packed texture as an input. Preserve high-resolution sources separately. Test imported compression, streaming, mip transitions and [memory](../../optimization/textures.md) in the packaged game.
