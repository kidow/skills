# Open-source tool selection

Start with built-in counters. Add one compatible tool to answer a specific unresolved question. Inspect current upstream maintenance, license, supported APIs, architecture and capture overhead. Pin the working revision. Distinguish development-only tools from code or codecs shipped to players. Use local captures and remove private paths, account data and proprietary content before sharing. Do not enable capture services in public builds.

| Project | Use | Limit or control |
|---|---|---|
| [Tracy](https://github.com/wolfpld/tracy) | Instrument native CPU zones, thread activity and supported GPU scopes | Check clock correlation, instrumentation density and client compatibility |
| [Perfetto](https://github.com/google/perfetto) | Correlate system scheduling, app markers and frame stalls | Record available trace sources and permissions on the target |
| [PresentMon](https://github.com/GameTechDev/PresentMon) | Inspect Windows presentation timing and pacing | Select the correct process, swap chain and timing field |
| [RenderDoc](https://github.com/baldurk/renderdoc) | Investigate one frame's passes, draws, resources and pipeline state on supported APIs | Capture changes execution. Use platform tools for Metal |
| [Spector.js](https://github.com/BabylonJS/Spector.js) | Inspect WebGL commands, shaders and state changes | Does not diagnose Canvas 2D or WebGPU |
| [Google Benchmark](https://github.com/google/benchmark) | Compare isolated C++ algorithms with fixed inputs | Verify optimized code still produces the expected result and retest the game |
| [meshoptimizer](https://github.com/zeux/meshoptimizer) | Evaluate mesh locality, simplification and compression | Check seams, skinning and decode cost |
| [Basis Universal](https://github.com/BinomialLLC/basis_universal) | Evaluate transcodable compressed textures | Measure target format, startup transcode, quality and resident memory |
| [Playwright](https://github.com/microsoft/playwright) | Replay browser interactions and collect repeatable evidence | Automation timing and emulation are insufficient for hardware sign-off |
| [pixelmatch](https://github.com/mapbox/pixelmatch) | Flag image differences at matched frames | Review masks and thresholds manually. Also compare motion and responsiveness |

## Practitioner evidence

[Factorio's belt redesign](https://www.factorio.com/blog/post/fff-176) represents spacing between consecutive items so fewer values change during ordinary movement. Test analogous grouping only when interactions and exceptions remain correct. [Intel's GDC session abstract](https://gdcvault.com/play/1026197/It-Doesn-t-Have-to) covers finding and quantifying problematic frames. [NVIDIA's GDC overview](https://www.gdcvault.com/play/1024810/Fixing-the-Hyperdrive-Maximizing-Rendering) introduces hardware metric triage. Treat these as investigation leads, not current tool compatibility claims.
