# Research with Shadertoy

Search [Shadertoy](https://www.shadertoy.com/) by visual mechanism and gameplay job. Try flow noise for mist, radial distance for cooldowns, or threshold masks for dissolves. Record a specific work URL, creator, visible behavior, assumptions, and date. If blocked, name the gap and use [Godot's guide](https://docs.godotengine.org/en/stable/tutorials/shaders/converting_glsl_to_godot_shaders.html), [Three.js examples](https://threejs.org/manual/pages/shadertoy.html) or [Defold's port](https://github.com/defold/sample-shadertoy). Do not report unseen works as inspected.

Separate the observable idea from implementation. Sketch the inputs, coordinate space, timing curve, blend, channel sources, pass order and persistent history. Decide what can be removed. Write an independent effect from the principle. Treat copied code, translations, textures and helper functions as [external material](licensing.md).

Never fetch or execute a remote shader during dashboard generation. No iframe or remote channel loading. Inspect local code for excessive loops, unbounded iterations and unknown inputs before enabling preview.
