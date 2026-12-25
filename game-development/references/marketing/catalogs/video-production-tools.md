# Capture and editing references

Check installed versions and platform support before selecting tools. No dependency is required for the offline dashboard.

| Tool | Suitable task | Verification |
|---|---|---|
| [OBS Studio](https://obsproject.com/) and [buffer setup example](https://obsproject.com/forum/resources/how-to-setup-instant-replay-in-obs-studio.613/) | Actual real-time play and approved temporary replay capture | Test application capture, audio routing and dropped frames on the target. The example is community guidance. |
| [OBS WebSocket](https://github.com/obsproject/obs-websocket) and [protocol](https://github.com/obsproject/obs-websocket/blob/master/docs/generated/protocol.md) | Approved event-triggered saves | Check the active buffer and save confirmation. Keep secrets out of records. |
| [Godot Movie Maker](https://docs.godotengine.org/en/stable/tutorials/animation/creating_movies.html) | Offline rendering of reproducible moves or camera paths | Compare speed against real-time play. Do not infer performance from offline frames. |
| [FFmpeg filters](https://ffmpeg.org/ffmpeg-filters.html) and [ffprobe](https://ffmpeg.org/ffprobe.html) | Trim, reframe, caption and inspect an export | Check actual duration, streams, dimensions and frame cadence. Confirm fonts and codec support. |
| [Kdenlive](https://kdenlive.org/) | Hand-tuned timing, audio and captions | Retain editable timeline and referenced media. |
| [Steam Timeline](https://partner.steamgames.com/doc/features/timeline) | Help players locate an event in Steam Game Recording | Test markers with recording enabled and normal gameplay with recording disabled. |
