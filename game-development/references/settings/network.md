# Online and communication preferences

Derive controls from the actual [communication paths](../multiplayer/social.md) and [voice channel matrix](../multiplayer/voice-chat.md).

Open only for connected features. Distinguish service status from settings. Show region, measured latency and matchmaking trade-offs when users can choose. Do not imply that a region change transfers save data. Explain restrictions during a match.

For communication consider voice and text channels, push to talk, input device, microphone test, per-player mute, block and report. Request device access at the relevant action. Provide a useful denial path.

Test offline launch, reconnect, region changes, microphone denial and revoked permissions. Ensure a muted channel stays muted after reconnect and that match restrictions are explained.
