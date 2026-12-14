# Verify gameplay UI

Follow [testing cadence](../testing/index.md). Reuse existing fixtures, evidence and approval records. Select only the affected rows for a small change. At milestones run the complete player journey on supported configurations.

| Risk | Setup and action | Expected evidence |
|---|---|---|
| Wrong game state | Drive empty, full, unavailable, pending and error states with known data | Labels and eligibility match game rules before and after rollback |
| Lost navigation | Enter, scroll, open a child, remove its opener and cancel | Safe focus, preserved selection when valid, no action leakage |
| Information overload | Combine primary action, subtitles, low resource cue and reward | Critical cue remains readable without obscuring play |
| Localization | Longest real strings, fallback glyphs, supported reading directions, maximum text scale | No missing glyphs, hidden costs, reversed signs or clipped actions |
| Sensory access | Muted audio, reduced motion, color-independent state and alternative input | Same actionable facts, timing and recovery |
| Performance | Repeated open and close, rapid updates, long lists, target hardware | No stale rows, listener growth, focus jumps or frame spikes beyond project budget |
| Visual drift | Compare with approved frame using matched state, camera and scale | Inspect geometry, tokens, icon meaning and transitions. Mask only justified dynamic regions. |

For a single cooldown-label fix, test rounding below one second, ready state, disabled reason and one live activation. Inspect adjacent labels at maximum scale. Avoid creating a permanent screenshot suite for that one change.

For a milestone, run launch through play, pause, settings, cancellation, results, retry and return where supported. Include a returning save and an interruption. Ask a player to complete one concrete task without coaching. Capture first wrong action, recovery, whether the cue was understood and the player's explanation. Separate observation from interpretation.

Record build, viewport, input, locale, setup, expected and observed result, evidence and remaining gaps. Use [visual regression](../testing/visual-regression.md) and [accessibility checks](../testing/accessibility.md). Simulated input or a static image cannot confirm physical reach or controller feel. Keep missing runtime checks explicitly unverified.
