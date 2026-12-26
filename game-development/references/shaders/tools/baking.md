# Decide how to deliver an effect

Try the simplest engine material first. Keep a shader live for continuous input, changing geometry, camera-dependent occlusion or a gameplay clock. Consider baking repeated costly details with a fixed appearance. A static noise sheet plus a live mask can retain responsiveness. Record the runtime part and track the sheet as a dependency.

| Criterion | Test |
| --- | --- |
| Responsiveness | Change direction or cancel mid-effect. Check timing of the exact gameplay cue. |
| Quality | Compare the smallest and largest intended sizes, silhouette, palette, alpha, repetition and seams. |
| Performance | Profile the minimum target after warmup with the peak visible count. Hold build, camera, seed, frame, resolution and quality constant. Measure cold compilation separately. |
| Memory | Compare actual resident textures, mip chains and buffers. Estimate uncompressed base bytes as width × height × bytes per pixel across all pages, then check engine allocations. |

Decide from those constraints and record the rationale. When the choice is uncertain, implement a small matched pair in one scene and record both captures, GPU times, memory and observations in [Shader Lab](../../../scripts/usage.md#shader-lab). Use the same measurement boundary for both. Ask before a change to core presentation or gameplay. No extra owner decision is needed for equivalent delivery.

For a bake, preserve editable inputs, seed, export command, duration, frame rate and pivot. Sample one loop without duplicating the endpoint. Pack atlas gutters for filtering and mips. Match straight or premultiplied alpha and linear or sRGB import. Scrub the loop seam, check timing at variable frame rates, confirm low-memory behavior and repeat in the packaged game. Retain an accessible fallback with the same cue.
