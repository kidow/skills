# Rhythm and music — Synchronization and chart design

Define how beat positions map to playback time. Separate song start delay, device calibration, and personal settings to avoid double correction.

## First prototype

Build a short chart with a steady beat, a tempo change, simultaneous inputs, and holds. Check audio and visual timing separately and record input timestamps.

## Design decisions

Specify candidate input selection, press and release judgments, combo breaks, and recovery after seeking. Display early and late errors separately.

## Verification

If mean error is similar early and late, check fixed offsets. If it grows over time, inspect clock conversion. Test wireless device changes, pauses, and delayed frames.

- **Timing boundaries** — [osu! · HitWindows.ResultFor](https://github.com/ppy/osu/blob/master/osu.Game/Rulesets/Scoring/HitWindows.cs) compares input offsets with allowed judgment windows. For each threshold, test just inside, exactly on, and just outside both early and late edges. Check that one input produces one consistent judgment across scoring, sound, and visuals.

Reference example from [osu! judgment system](https://osu.ppy.sh/wiki/en/Gameplay/Judgement/osu%21).
