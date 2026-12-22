# Hide and seek

Combine [asymmetric roles](asymmetric.md), [PvP](pvp.md) and, for social rounds, [party play](party.md). Return to the [multiplayer route](../index.md) for session and test planning.

## First experiment

Build one room with a bright surface, a shaded surface, a moving sightline and two exits. One player chooses concealment while the other has a limited reveal action. Play once from each side, then repeat on the lowest supported graphics preset. Save matching hunter and hider views at the same instant. Ask what gave the hiding place away.

[SCRIBBLE HUNT](https://store.steampowered.com/app/4864560/) uses color, lighting and material matching in a contest for two to ten players. For this type of game, put one credible surface treatment into the first playable test. A flat placeholder cannot answer a question about camouflage.

## Decisions

- Define preparation, search, detection, escape or elimination, end reveal and role rotation. For each transition assign the timer owner, what a late joiner can learn and whether a last-instant detection beats expiry.
- Specify the allowable palette or surface IDs, transforms, collision bounds and reveal duration. Sync the accepted disguise parameters and revision. If a finish is sampled from the world, define the source surface and coordinate space. Avoid relying on a local screenshot to match another client's lighting.
- Check hidden labels, outlines, shadows, reflections, footsteps, interaction prompts, minimaps and camera clipping. Choose intentional clues. Preserve counterplay across contrast aids, lower resolution, different light quality and reduced foliage.
- Budget search area by number of seekers, scan time, route overlap and reveal resources. Give stationary hiding and risky relocation different costs. Prevent a spectator or eliminated teammate from revealing live positions through markers or voice.

## Scale and stop conditions

Replay identical placements across supported hardware and role ratios. Track first detection time, missed searches, false reveals, repeated winning locations and rounds with no meaningful contact. Test rejoining while disguised, detection at a phase boundary and role swaps after the reveal.

Do not expand the map if one graphics setting exposes hiding places, a disguise can occupy an unreachable space, peers disagree on detection or a seeker can sweep the entire scene without making choices.
