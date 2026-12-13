# Compose the in-game menu

Start with the current gameplay capture and the approved [UI](../../production/screens.md) and [type roles](../../typography/hierarchy.md). Pick the smallest surface that supports the task. Reuse button sizing, spacing, focus rings, disabled states, icons and feedback. A pause menu does not require another four-way design round when these choices are settled.

## Choose the surface

- Centered overlay for a short list in stopped play. Dim the world enough to preserve label contrast. Keep useful context visible.
- Side panel for a live match, build summary or tactical context. Reserve a visible region for the ongoing action, player status and session warnings. Place the panel away from critical HUD cues.
- Full screen for dense management or settings. Keep the destination, return path and any running timer visible. Restore the previous page and focus when backing out.

## Compose a representative frame

For a checkpoint campaign use a header with Paused and the current area, a focused Resume action, then Restart checkpoint, Controls and Settings. Separate Return to title with space or a divider. Put the last confirmed checkpoint and relevant loss next to the exit action. Use the footer for current-device select and back prompts. Remove unsupported actions. For a live match replace Paused with Match in progress and show what continues.

At the narrowest width collapse secondary columns before shrinking text. Allow scrolling with the focused item and required warnings visible. Respect safe areas, touch targets and the largest supported text scale. Test busy, bright and dark frames. Prefer a simple scrim when blur obscures play or exceeds budget. Keep transitions brief, respect reduced motion and use UI time so the first and last frames never hang.
