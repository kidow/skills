# A local fragment study

Use the game engine first for depth, lighting, custom buffers or gameplay timing. For a small independent study, use Shader Lab's opt-in WebGL 2 preview or the optional [glslViewer](https://github.com/patriciogonzalezvivo/glslViewer) CLI. The viewer's license does not cover third-party examples or inputs.

- Check the installed version and help. Confirm the source exists first, since the viewer can create a missing file. Review includes, assets and any live reload paths. Use a disposable folder and a new output name.
- For a compatible installation, try `glslViewer --headless -w 640 -h 360 effect.frag -E screenshot,preview.png`. Inspect the result and any compiler messages. If headless rendering or the CLI options are unavailable, use an engine capture.
- Use a fixed test time, seed and viewport for comparisons. Bind the viewer's uniforms such as `u_time` to the same units as the engine. Adapt the study for [Shader Lab](../../../scripts/usage.md#shader-lab) separately. Review the final local fragment before enabling Play. Keep untrusted code out of all previews.
- Reproduce the effect with the actual engine inputs, precision, color space and blending. Store real gameplay captures and measurements in the review.
