# Voice and spatial communication

Use only for games that benefit from spoken communication. Decide whether built-in voice, platform party chat, text, contextual pings or deliberate silence fits the loop. Design [non-voice alternatives](social.md) first. Character dialogue generation is unrelated to live player communication.

## Define who can hear whom

For spatial speech compare the [local rendering paths](../audio/steam-audio.md) with synthetic sources. Steam Audio can spatialize decoded sound. Steam Voice and recipient authorization remain separate. Acoustic attenuation cannot enforce privacy.

For Steam cooperative and party games where conversation is central, implement Steam Voice with Steam networking first and include usable contextual pings without a microphone. Apply the same distance, team and life-state rules to both. Follow the [Steam implementation path](platforms/steam.md). If the game works without live speech, keep the lightest adequate interaction. Seek approval for a new provider or recurring service. Never make a cost estimate for the whole system from the voice API price alone.

Write a sender and receiver matrix for lobby, active, downed, dead, spectator, reconnect, results and party return. Restrict channels before mixing. A scalar volume of zero on an opponent's machine is insufficient for secret information. Test the actual transmitted and audible sets with synthetic sources.

- Separate device permission, capture, transmission and playback. Show which channel is active and when speech leaves the device. Offer input selection, level test, push-to-talk or agreed activation mode, per-player volume, mute and block. Handle a missing device and revocation during play without silently enabling a new microphone.
- For proximity, test conversation distance, falloff, door occlusion, floors and transitions at the boundary. Avoid rapid toggles with a small hysteresis band. Test perspective in third-person and spectator cameras. If exact positions are private, avoid exposing them through nameplates or subtitles.
- For radio, define channel membership, range, battery, simultaneous speakers, equipment drops and whether local speech is also audible. Avoid delayed double playback. Preserve useful team cues when music and effects peak.
- Decide whether creatures respond to an explicit talk action or another game signal. Make that rule legible and provide an equivalent silent action. Do not analyze or store raw speech by default.
- Clear channel membership on seat changes. Reapply mute and block choices before receiving audio on rejoin. Distinguish muting one's own transmission, silencing another participant locally and a moderator restriction. See [EOS voice controls](https://dev.epicgames.com/docs/epic-online-services/multiplayer/voice-and-rtc-interface/voice-interface/using-voice) and [room transitions](https://dev.epicgames.com/docs/epic-online-services/multiplayer/voice-and-rtc-interface/voice-interface/status-transition-tools).

Test a denied microphone, two simultaneous speakers, one blocked sender, a role change, mid-call device switch, dead-to-live boundary and loss of the voice service. Record channel outcomes and interruption duration in the [local report](records.md). Keep recordings, account IDs, credentials and private chat out of it.
