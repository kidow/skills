# Unity

Use [Unity Profiler target capture](https://docs.unity3d.com/6000.0/Documentation/Manual/profiler-profiling-applications.html) for the installed version. Connect to a development player on the target. Label editor-only measurements. Start without Deep Profiling and add narrow markers around suspected work.

Inspect CPU Timeline for main, render and worker activity, GC allocations and waits. Compare a slow frame with adjacent frames. Inspect Frame Debugger pass order and batching reasons. Compare memory snapshots after repeated scene loads if available. Measure changes again in a non-development build with matching backend and quality. Keep unsupported counters unknown.
