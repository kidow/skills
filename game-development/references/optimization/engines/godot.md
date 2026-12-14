# Godot

Follow [CPU profiling guidance](https://docs.godotengine.org/en/stable/tutorials/performance/cpu_optimization.html) matching the engine branch. Compare script self time and inclusive time, physics, idle work, nodes and orphan counts. Use visual profiling when supported by the renderer.

Isolate scene-tree churn, signal connections and per-node callbacks before moving work to lower-level APIs. Compare exported builds with the same rendering backend. Replay scene replacement and confirm freed resources and gameplay events.
