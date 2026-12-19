# Playable game AI

Use for opponents, companions, NPC routines, crowds or automated factions. Start from the [behavior overview](../ai/behavior.md) and choose one observable decision. Define what players should be able to notice, predict and counter before adding complexity.

## From perception to action

| Stage | Decide | Check in a replay |
| --- | --- | --- |
| Sense | Range, field of view, hearing attenuation, occluders, team reports and update frequency | Step behind a wall, create a sound elsewhere and stay silent. Inspect the information available at the decision tick. |
| Remember | Last known position, confidence decay, expiry and ownership of shared knowledge | Break sight during pursuit. The enemy searches the remembered location and eventually gives up. |
| Decide | Legal actions, priorities, tie-breaks, minimum commitment and interrupt rules | Force two equal actions. Ensure small score changes cannot rapidly flip behavior. |
| Move | Agent dimensions, reachable goals, cost fields, avoidance and reservations | Close a door, remove a bridge or occupy a narrow choke. Bound retries and fall back to a reachable goal. |
| Act | Telegraph, cost, attack slots, cancellation, cooldown and recovery | Interrupt a wind-up, remove the target and ensure reservations are released. |
| Explain | Show the state, intended action and relevant warning through the game's cues | Ask a player what they think will happen next and how to prevent it. |

A hidden target's true location should affect only explicitly designed capabilities. If the game allows exceptional knowledge, communicate the rule, duration and counterplay.

## Select the smallest controller

- **State machine** for a guard with a few distinct phases. Example transitions are patrol → alert on noise, pursue on confirmed sight, search on lost sight, return on timeout. Interrupt any state on defeat. Test an alert and defeat on the same tick.
- **Behavior tree** for reusable, ordered checks. Place hard safety conditions above routine tasks. Specify whether a running action can be preempted, and verify cancellation cleans up movement, animation and reserved objects.
- **Utility scoring** for competing valid goals. Reject illegal actions first. Normalize input ranges. Example scores are missing-health fraction times cover availability for retreat and hit probability times target priority for attack. Require a margin before switching and log the winning inputs. Test both sides of that margin.
- **Search or planning** for turn tactics, economic agents or long dependency chains. Specify legal observations, branching limits, search horizon, a per-decision budget and a valid fallback. Compare against a simple scripted opponent across paired maps, starting sides and seeds. Include a budget exhaustion case.
- **Routines and crowds** for ambient NPCs. Assign time windows, reachable destinations and occupancy limits. Check a missed appointment, day transition, unloaded region and resumption near the player.

## Multiple agents and cost

Give shared resources a single owner and an expiry condition. For example, two melee attack slots can leave other agents flanking or waiting. Release slots when an attacker is interrupted, despawns or loses its path. Ensure allies can yield a doorway, avoid blocking aim and return after separation.

Update expensive perception or path queries in staggered groups. Replan on a meaningful change or a measured stall. Use coarser updates for distant actors only where the game permits. Compare worst-frame AI time, path backlog, reaction latency and visible state changes under the target crowd load. Recheck behavior on the minimum device and across save/load.

## Difficulty and validation

Vary reaction delay, aim error, look-ahead or coordination one at a time. Keep observable information and difficulty promises consistent. If adaptation is part of the design, specify the signal, bounds, cooldown, reset and modes where it is disabled. Test repeated intentional failures, comeback streaks and difficulty changes mid-save. Ask the owner before changing competitive fairness or an established difficulty policy.

For a failing decision, capture a short trace of tick, seed, perceived facts, candidates, rejection reasons, chosen action, path status and outcome. Replay the same setup after the fix. Check stuck time, simultaneous pressure and time available for counterplay. Bring one representative encounter to [direct play](playtest.md) to learn whether the opponent felt readable and fair.
