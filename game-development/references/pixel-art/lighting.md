# Light and material review

Choose a primary light direction and a shading method per scene. Document moving sources and emissive exceptions. Compare one actor, a prop and a wall together against the approved [palette](palette.md).

- Painted light: group planes into a few connected values. Check that highlights face the key and contact shadows ground the feet. Mirroring a pose may require repainting the lit side. A dark ring around every edge can create pillow shading. Parallel stair steps that trace an outline can produce banding. Break the alignment where it obscures the form.
- Dynamic light: begin with a neutral base. Use normals or material masks only when needed. Move a lamp past the actor, toggle it off and check nearby surfaces, occlusion and shadow direction. Avoid baking the same moving light into the base. Quantize final lighting only for a strict palette. Check for popping at thresholds and profile on the weakest supported target.
- Dithering: anchor a wall pattern in world coordinates, a moving prop in local coordinates and scrolling scenery in its layer. Pan slowly in both directions. A pattern sliding across the surface is a defect unless an intentional screen overlay was approved.

Capture lights off, typical light and peak effects at the same pose. Compare in grayscale for gameplay priority, then in color for material identity. Preserve visible hazards and UI. For advanced experiments see [pixelcore](https://github.com/xikhar/pixelcore). Keep its runtime optional and review compatibility before adopting shader techniques.
