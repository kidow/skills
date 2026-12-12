# Beat synchronization and timing judgments

Choose an authoritative audio timeline. Separate chart time, playback offset, input latency, and display calibration. Check synchronization near the beginning and end and after pause or seek.

- **Timing boundaries** — [osu! · HitWindows.ResultFor](https://github.com/ppy/osu/blob/master/osu.Game/Rulesets/Scoring/HitWindows.cs) compares input offsets with allowed judgment windows. For each threshold, test just inside, exactly on, and just outside both early and late edges. Check that one input produces one consistent judgment across scoring, sound, and visuals.
