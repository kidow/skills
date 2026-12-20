# System and presentation priorities

Start with the [decision-changing risk](priority-selection.md). Use these defaults to choose a first experiment. Systems means rules and simulation lead. Presentation means the perceived experience leads. Together means the test needs both. All three require a playable action. For hybrids combine relevant rows, remove duplicate work and select one decisive risk. Ask only when the core promise or scope is ambiguous. Override the default when evidence warrants it and explain why.

For presentation-dependent games build one representative scene with the minimum credible imagery, timing and sound. Change one cue or rule per comparison. A failed or inconclusive test calls for a smaller retest before expensive content work. Keep formal art, UI and type decisions in their existing sequence.

| Guide ID | Lead | First playable test | Essential presentation | Observe |
| --- | --- | --- | --- | --- |
| action | Together | Dodge one attack and counter | Startup pose, contact cue and recovery | Can players time a counter deliberately? |
| action-rpg | Together | Fight one enemy with two skills | Reach, hit stop and damage cues | Does each skill change positioning? |
| board | Systems | Play one contested turn | Legal moves and turn ownership | Can opponents explain the outcome? |
| card-tcg | Systems | Resolve a counter and chained effect | Targets and resolution order | Can players predict the chain? |
| casino | Systems | Simulate a stake and payout with test points | Odds, stake and net change | Is risk understood before commitment? |
| casual | Together | Complete and retry a single gesture | Immediate motion and success cue | Can a newcomer repeat it unaided? |
| collection-rpg | Systems | Swap a party member against one threat | Roles and synergy indicator | Can players justify the swap? |
| deduction | Systems | Infer one answer from two clues | Searchable clues and contradictions | Is the answer deduced without guessing? |
| extraction-shooter | Together | Choose exit or another loot room | Footsteps, exit marker and loss stakes | Does risk change the route? |
| fighting | Together | Block, punish and reset | Frame-readable poses and hit confirmation | Is the punish reproducible? |
| horror | Presentation | Cross one threatened corridor | Light falloff, spatial noise and silence | Where does hesitation begin and why? |
| idle | Systems | Simulate active play and a return | Elapsed time and earnings breakdown | Is the next choice clear after return? |
| incremental | Systems | Choose upgrades or automation | Rate change and time to afford | Do players reconsider the next purchase? |
| looter-shooter | Together | Swap two drops in one encounter | Fire rhythm, impact and stat deltas | Does the drop alter combat behavior? |
| management-simulation | Systems | Recover from one supply shortage | Flow and bottleneck indicators | Can players trace the cause? |
| mmorpg | Systems | Two clients share a contested objective | Presence, ownership and sync cues | Do both see a consistent result? |
| moba | Together | Trade around one lane objective | Range, teams and cooldown tells | Can players identify a safe opening? |
| open-world | Together | Navigate a fork to a landmark | Sightlines, scale and silhouette | Do players orient without a waypoint? |
| platformer | Together | Jump a gap and recover | Camera, edge and landing cues | Can players correct the next jump? |
| puzzle | Systems | Solve a minimal rule interaction | Legal state and undo feedback | Can players transfer the insight? |
| racing | Together | Brake and turn on one bend | Camera speed, tire sound and drift | Can drivers adjust the braking point? |
| rhythm | Together | Tap one calibrated phrase | Real beat, synchronized notes and hit feedback | Compare input offsets and perceived fairness |
| roguelike | Systems | Retry a room with two builds | Effect triggers and build summary | Do builds lead to different tactics? |
| rpg | Systems | Resolve a choice and revisit it | Consequence and persistent state | Can players identify their influence? |
| sandbox-crafting | Systems | Gather, craft and place one tool | Placement ghost and recipe cost | Does the tool unlock a new action? |
| simulation | Systems | Perturb one simulated variable | State trend and causal feedback | Can players predict the response? |
| social-deduction | Together | Run one hidden-role vote | Private cues, speech order and vote result | Does discussion change the vote? |
| sports | Together | Set up and score one point | Ball trajectory, timing and possession | Can players distinguish skill from luck? |
| strategy | Systems | Choose attack or defense | Threat range and turn preview | Can players anticipate retaliation? |
| strategy-simulation | Systems | Allocate one contested resource | Map pressure and delayed cost | Is the opportunity cost understood? |
| survival | Systems | Trade shelter for supplies | Threat proximity and depletion | Does scarcity change a route? |
| team-shooter | Together | Coordinate one objective push | Team outlines, directional sound and hits | Can players locate allies and threats? |
| tower-defense | Systems | Counter two waves with limited funds | Path, range and leak cues | Does placement adapt to wave composition? |
| turn-based-rpg | Systems | Interrupt a predicted enemy turn | Turn order, cost and status icons | Can players plan a second turn? |
| visual-novel | Presentation | Play a short consequential exchange | Portrait expression, text pacing and sound | Do players understand the emotional stakes? |

For custom games derive a row from the player promise. For cozy play try one tactile interaction with ambient sound and check whether repetition feels relaxing. For dress-up test layering two garments with representative materials and ask what makes a combination desirable.

## Stage boundaries

1. Discovery. Record the leading risk, system, minimum cue and deferred work. Avoid a component library for an unproven mechanic.
2. Prototype. Use temporary roles and one representative action. Verify perception and rules in the same playtest. Reuse the existing feedback, decision and evidence. After an advance verdict, select art, layout and typography before scaling.
3. Vertical slice. Consolidate [approved standards](../design-system/index.md), tokens and feedback for the finished path. Register actual shared elements in the [showcase](../design-system/showcase.md). Test state transitions and in-game parity.
4. Production. Extend by reuse, register new consumers, verify changed families and track exceptions. Estimate repeated work with the existing slice measurements.
5. Release. Recheck the full inventory, consistency, approved exceptions and exclusion of development fixtures against the candidate. A deferred check never counts as release proof.

Use discovery.json priority with lead (Systems, Presentation or Together), risk (existing risk ID), system, cues and defer. Use the linked risk's why, test and signal. Revisit when the critical assumption changes. Keep resolved risks for evidence. The dashboard reads guide IDs from progress.md. Without discovery.json legacy projects retain full checks. The first two phases defer unfinished formal standards and showcase work until slice. Package exclusion waits for a candidate SHA256 or a release check. Existing verified evidence, exclusions and confirmed deviations remain visible.
