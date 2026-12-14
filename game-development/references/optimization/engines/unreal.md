# Unreal Engine

Use [stat commands](https://dev.epicgames.com/documentation/en-us/unreal-engine/stat-commands-in-unreal-engine) in a compatible build. Start with `stat unit` to compare Frame, Game, Draw and GPU times. Separate waits from productive work.

Capture a narrow Unreal Insights trace for the suspect interval. Inspect task dependencies, asset loads and allocation events with the relevant channels enabled. For expensive render passes inspect GPU timing and scene complexity. Compare cooked builds with matched scalability settings and shader cache state. Verify the shipping path separately.
