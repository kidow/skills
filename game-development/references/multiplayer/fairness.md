# Test fairness across perspectives

Define what a player should be able to see, hear, decide and contest at each phase. Use the [architecture](architecture.md) to locate trusted decisions. Separate a friendly result from a [competitive ranking](../systems/competitive-ranking.md) or valuable award.

## Resolve contested decisions

- For a tag at the round boundary, define the authoritative clock, eligible action window, hit shape, simultaneous action rule and whether recent poses can be considered. Bound any rewind by the tested history and valid input timing. Compare a runner already behind cover with a seeker seeing the earlier pose. Record both perspectives and the decision step.
- For shared loot, validate actor, range, item revision and role at commit time. Resolve simultaneous claims once. Keep the losing interaction intelligible. Retry settlement through the existing durable result check.
- Keep undisclosed information out of unauthorized client state where possible. Check team markers, map hints, nameplates, injury audio, dead-player chat and spectator views. [Riot's visibility work](https://www.riotgames.com/en/news/demolishing-wallhacks-valorants-fog-war) shows the tradeoff between withholding unseen positions and making an opponent appear in time.

## Compare matched rounds

Swap seats, roles and host on the same map. Record population, party familiarity, skill, role, spawn, latency range, display settings, successes, failures and exits. Compare discovery time, false detections and perceived cause alongside role wins. Show sample counts. Different role objectives may warrant different target outcomes.

For camouflage play, compare the lowest and highest supported texture, shadow, lighting and contrast settings at fixed distances. Identify a missing occluder or a distinctive material change that gives away a player. Use [Riot's shader clarity discussion](https://www.riotgames.com/en/news/valorant-shaders-and-gameplay-clarity) to design consistent gameplay cues while retaining accessibility. For local play rotate controller types, split-screen positions and seating distance. Repeat the same rounds after changing one variable.
