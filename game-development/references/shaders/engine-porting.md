# Port and verify

Map mainImage output and fragment coordinates explicitly. Separate object UVs from full-screen positions. Recreate time, resolution, mouse, channel sampling and frame history only as needed. Document texture origin, repeat, filtering, precision and color space. Allocate separate read/write history targets and reset them on resize.

- Godot: choose CanvasItem or spatial material. Check UV, FRAGCOORD, TIME and viewport dimensions against the [conversion guide](https://docs.godotengine.org/en/stable/tutorials/shaders/converting_glsl_to_godot_shaders.html).
- WebGL: bind uniforms explicitly, verify extensions and handle context loss. Compare the [Three.js approach](https://threejs.org/manual/pages/shadertoy.html).
- Unity: match the active render pipeline, translate math to Shader Graph or HLSL and verify variants in a player build.
- Unreal: choose material domain, convert spaces and inspect the actual packaged quality tier.
- Defold: verify material constants and render script order against the [sample](https://github.com/defold/sample-shadertoy).

Test matching camera, seed, aspect ratio and clock. Explain deliberate differences. Use real captures for engine-specific or multipass effects.
