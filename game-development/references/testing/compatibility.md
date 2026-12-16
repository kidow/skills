# Target coverage matrix

For desktop targets add the [PC support checks](../quality/pc-compatibility.md). Across platforms verify [input paths](../input/testing.md) for the devices actually offered.

Derive rows from supported [engines](../engines/index.md), distribution targets, input devices, display constraints and known risks. Include the lowest supported configuration and a representative common device. Pair independent factors where practical. Always include high-risk combinations explicitly.

Web: test hosted origin, embed, focus, browser storage and resize. Mobile: orientation, safe areas, touch, interruptions, thermal pressure and app restore. Desktop: window modes, monitor changes, scaling, controller hot swap and display recovery. Include install and update paths on supported platforms.

Record the actual OS, browser or runtime, hardware, input, build and scenario per row. Separate simulated and physical results. When a target is missing, name the substitute, what it cannot establish and the smallest remaining device task.
