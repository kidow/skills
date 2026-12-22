# Player protections and moderation

Map exposure at discovery, invitation, game, voice, spectating and recent players. Apply platform communication privileges before displaying chat or joining media. Use restricted defaults where the platform requires them. Check the actual audience and platform with [compliance review](../compliance/review.md).

| Control | Intended outcome | Test |
| --- | --- | --- |
| Mute | Stop the selected local channel quickly | Toggle during play, respawn and reconnect |
| Block | Enforce supported contact restrictions and explain limits | Join a mutual friend's room and try a second invitation |
| Report | Accept a category and minimal context, confirm receipt without exposing reporter identity | Report after departure, retry a failed submission without duplication |
| Remove | Apply authorized room moderation without transferring admin privileges | Attempt removal as an ordinary member and as the room owner |
| Sanction | Enforce the reviewed decision for the right identity, duration and scope | Check active, expired and appealed states with test profiles |

Separate incident intake from enforcement. Do not equate a report count with guilt. Assign a reviewer, retention period, access boundaries, escalation route and appeal path before exposing public communications. Avoid duplicating private reports, platform identities or voice recordings in the dashboard. Use synthetic cases and aggregate outcomes.

[EOS sanctions](https://dev.epicgames.com/docs/epic-online-services/trust-and-safety/sanctions-interface/sanctions-guide/sanctions-intro?lang=en-US) illustrate an enforcement service. Confirm actual provider behavior for each path. Document who handles cases if the provider is unavailable. Keep any external submission, service connection or public announcement separately authorized.
