# Browser engines

Use [Chrome DevTools Performance](https://developer.chrome.com/docs/devtools/performance/overview) to correlate frame callbacks, long tasks, script stacks, garbage collection, layout and paint. Separate browser scheduling from actual presentation. Compare supported browsers independently.

For Canvas 2D inspect pixel readback, full-buffer writes and offscreen cache invalidation. For Phaser or PixiJS check the active renderer and batch breaks. For Three.js or PlayCanvas inspect visible objects, passes and resource lifetime. Use [Spector.js](https://github.com/BabylonJS/Spector.js) only for WebGL. Replay identical camera movement without capture and verify input and image quality.
