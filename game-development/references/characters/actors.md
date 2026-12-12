# Characters in play

Map the player's verbs to controls, costs, animation states, interruption and recovery. For each NPC define role, spawn conditions, schedule, awareness, relationship, interaction, fallback location and saved fields. Separate [authored beliefs](../narrative/world.md) from [runtime choices](../ai/behavior.md).

Build a schedule table by place, time window, travel allowance and priority. Define what happens during dialogue, fast travel or a missed appointment. Test an NPC arriving late, a closed route and an absent quest giver. Ensure required objectives have a fallback.

For companions define party limits, substitution, follow behavior and catch-up when separated. For factions identify which actions change reputation, how thresholds affect dialogue or access, and how a mistake can be repaired. Test incompatible allegiances and threshold ties.

For opponents and bosses define the decision each pattern teaches, cue, duration, counterplay and recovery. Introduce one pattern before combining it. Give phase changes an observable cause and handle simultaneous transitions, checkpoint restoration and skipped phases. Verify readability without color or audio alone. Bound spawns and remove inactive actors on scene exit.
