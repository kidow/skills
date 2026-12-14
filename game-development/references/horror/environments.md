# Space as evidence

Use [layout planning](../levels/layout.md) and retain the existing map approval process. Mark the critical route, a stable landmark, optional inspection points, sightlines, sound paths, return route and recovery space. Specify where players can safely read, save or change settings.

## Two-pass prototype

1. Build a short route from the desk past a lift to a mail slot. Teach its order using a floor pattern and a distinctive sound. Establish a reason to return.
2. On the return change exactly one property, such as the number of doors. Keep collision, return controls and exit signage consistent unless the route change is the tested rule.
3. Assign the change a stable event ID. Commit geometry, collision, navigation, lighting and audio state together outside a visible transition. Define what a player looking backward sees. Preserve chosen state on reload.
4. Compare a control pass with the altered pass. Ask players to trace the route and describe the difference. If both versions lose players at the same corner, fix navigation first.

For impossible spaces, record logical room ID separately from physical instances. Test marker persistence, dropped objects, map overlays, companions, co-op separation and reverse entry. For procedural layouts, validate a reachable exit and the required clue order across seeds using [generation](../levels/generation.md).

[POOLS](https://store.steampowered.com/app/2663530/) demonstrates a spatial premise without a pursuing monster. The [Amnesia postmortem](https://frictionalgames.com/2011-07-amnesia-post-mortem/) describes moving away from a hub. Compare the cost of revisiting branches with a controlled return path before expanding the map.
