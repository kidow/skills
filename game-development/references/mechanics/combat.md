# Combat and abilities

Use the parts that affect timing, damage or ability choices. For turn-based combat, replace frame windows with explicit turn phases and action points.

## Movement, targeting and contact

- Tune approach speed, stopping distance, acceleration and turn rate against a representative arena. Put the same target near walls, on a slope and at the edge of a ledge. Check the result at the slowest supported frame rate and with each active control scheme.
- Pick the source of aim, the point that actually fires and what counts as cover. For a camera-offset projectile, select the aim point from the camera and sweep from the muzzle to that point. A clear view can still leave the muzzle blocked. Decide how aim assist breaks ties and releases a lost target.
- State whether an attack uses an overlap, a ray, a swept volume or travel time. Separate damage volumes from hurt volumes. Give a swing an activation ID, deduplicate contacts per target and specify multi-hit intervals. Test a very fast projectile, a large enemy with several colliders and a dodge crossing the attack.
- Draw the intended and resolved contact in development. Align the strike cue, animation, sound and feedback with the authoritative tick. After hit stop, verify timers, buffered input and held buttons.

## Action contract

Write a compact timeline from input through recovery. Include acceptance, resource debit, interrupt and refund, cancel windows, cooldown start, combo expiry and the first legal next input. Pick one order for simultaneous inputs, stuns, kills, healing and shields. Test a held input across a pause and a release on the last buffered tick.

Example at 60 simulation ticks per second

| Window relative to acceptance | Rule | Boundary to replay |
| --- | --- | --- |
| 0–5 | Pay once, expose telegraph, allow stun to cancel | Stun at 5 vs 6 |
| 6–8 | One contact per target | Enter at 8, re-enter at 9 |
| 9–17 | End damage and let a dodge cancel recovery from 13 | Dodge at 12 vs 13 |
| 18 onward | Return to ready, consume one buffered attack if legal | Two inputs in one buffer |

Record invulnerability, armor and interrupt resistance separately. A hit can deal damage without staggering and can trigger different feedback. Define the equivalent order for reactions, ties and simultaneous deaths in turn-based games.

## Damage and effects

Make the order executable. As a worked example, 20 base damage plus 5 weapon power, multiplied by 1.2 and then a 1.5 critical, yields 45. Subtract 8 armor, apply 25% resistance and floor once for 27. A 10-point shield absorbs 10 and HP loses 17. Decide whether a zero-damage hit procs on-hit effects, which costs trigger on miss and which effects can trigger one another. Bound recursion.

For each effect choose its source key, stacking rule, cap, refresh or extension policy, snapshot or live scaling, periodic tick cadence, cleanse and death behavior. Applying poison again exactly on its expiry tick must have one reproducible result. Restore remaining durations and the next tick through save/load where supported. Verify that pausing or switching zones cannot double a tick.

## Ability progression and tuning

- Represent prerequisites as stable IDs, detect cycles and unreachable nodes, and test a legal build at each relevant budget. Handle respecs with dependent unlocks, equipped skills, active cooldowns and refunds as one transaction.
- Compare time to defeat, hits survived, resource downtime and recovery opportunities across a basic loadout, an extreme synergy and a deliberately weak build. Check both a single target and groups. Separate missed telegraphs from excessive enemy health.
- Use [Balance Lab](balance-lab.md) for a simplified turn race. For real-time combos, movement, healer loops or cooldown interactions, run the same inputs through the actual game rules. Inspect [enemy decisions](ai.md) and [playtest evidence](playtest.md) before changing numbers.
