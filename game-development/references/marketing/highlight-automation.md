# Optional capture for unpredictable moments

Default to reproduction notes and a deliberate retake. Only propose automatic buffering for chance-driven or emergent play that is impractical to restage. Obtain explicit approval for the session, sources, retention, disk budget and stop conditions before enabling it. Never turn it on during initialization, ordinary testing, dashboard refresh or player builds.

1. Define a meaningful event using the current rules. For a comeback compare the previous deficit with the winning action. For co-op pair a rescue attempt with its outcome. Log a monotonic timestamp and build, not chat or account data.
2. Use a local [OBS replay buffer](catalogs/video-production-tools.md). Include time before and after the event. For a ten-second lead and five-second reaction, wait five seconds before saving a buffer longer than fifteen seconds to allow for command latency. Calibrate against a visible marker. Do not depend on exact keyframe alignment.
3. Keep control authenticated and local. Deduplicate overlapping events. Confirm the file actually exists and plays. On failure, disk pressure or excessive frame cost stop capture and fall back to notes. Stop the buffer at session end.
4. Review privately and keep selected evidence only. Steam Timeline event markers are a separate optional player-facing feature. Do not enable recording or sharing for players automatically.
