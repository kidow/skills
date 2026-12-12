# Roguelike and roguelite — Run variation and reset boundaries

Distinguish temporary state, player knowledge, and permanent unlocks. First check whether runs create new choices without permanent upgrades.

## First prototype

Build a run with two branches and three combinable rewards. Decide what the player knows before choosing and what appears on arrival.

## Design decisions

Validate the required path before adding optional rooms. Separate map, reward, and decoration random streams so cosmetic changes preserve progression.

## Verification

Try alternate decisions on the same seed. Test failure resets, resuming, and simultaneous success and failure in the last room. Watch for mandatory unlocks. Record generator version, seed, and action sequence. Check exits and required resources across seeds.

Reference example from [Spelunky on randomized environments](https://spelunkyworld.com/whatis.html).
