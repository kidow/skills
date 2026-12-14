# Agree on performance targets

Before committing minimum specifications, research current comparable games in the same genre on the intended platforms. Record dated system requirement links, device class, workload and any documented resolution, settings and FPS. A storefront minimum alone does not establish sustained performance. Compare with a representative prototype on available devices. Distinguish published claims, estimates and measurements.

Propose minimum and preferred hardware profiles, resolution, quality preset, refresh and power conditions. Explain reachable audience, expected peak workload and quality or production costs. Present the minimum specification and core targets for owner approval. Ask one unresolved decision at a time. Reuse existing approvals. Leave draft values provisional and continue independent work.

Set limits per target and scenario using the [budget record](templates/budget.md). Include frame pacing, startup or transition, input response and memory. Add download, battery, server tick or other constraints only where material. Reserve headroom for unfinished systems. Revisit assumptions after scope, hardware or engine changes.

A frame interval is 1000 / FPS milliseconds. Examples: 30 gives 33.33, 60 gives 16.67, 90 gives 11.11, 120 gives 8.33 and 144 gives 6.94. Specify how often misses are permitted. CPU and GPU stages may overlap. Do not add their durations as a prediction of the display interval.
