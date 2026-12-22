# Multiplayer development

Use the game's [genre](../workflow/genre-priorities.md) to identify its core loop and these modes to identify what players do to one another. An online leaderboard, cloud save or shop alone does not imply shared play. Keep online services in [delivery](../delivery/online.md) even for solo games.

## Start with a shared choice

1. Define who plays with whom, what each participant knows, which action affects someone else and how a round ends. Specify the smallest viable group, normal party, maximum seats, expected session length and target platforms. Ask one unresolved, consequential question at a time.
2. Select only relevant modes below. Write one falsifiable prediction and the smallest shared scene that would disprove it. Keep inputs, visibility, audio and timing credible where essential. For an online game run at least two clients early. For couch play assign independent seats. Include the hardest technical risk before investing in content.
3. Automate routine checks and [test with people](testing.md) at least once before deciding the core is fun. Reuse the existing [prototype decision](../workflow/prototype-experiments.md). Keep the direction open if real participants are unavailable. Advance independent tasks while waiting.
4. Take one group from first entry to a second round, including a failure. At the [vertical slice](../workflow/vertical-slice.md), verify the actual input, networking and platform path, representative art and sound, joining, pause, recovery, observation and exit.
5. During production, test population boundaries, balance and cost. At release rerun the installed package on the promised setup and follow [operations](../delivery/live-ops.md) and [retirement](../delivery/preservation.md) where applicable. Maintain the local [Multiplayer report](records.md) throughout.

## Combine modes

| Mode | First question |
| --- | --- |
| [PvP](modes/pvp.md) | Can both sides explain the outcome and identify counterplay? |
| [Cooperative](modes/cooperative.md) | Does a teammate change a meaningful choice? |
| [Asymmetric](modes/asymmetric.md) | Is each role worth playing again? |
| [Party](modes/party.md) | Can newcomers join the fun without long waits? |
| [Hide and seek](modes/hide-and-seek.md) | Is detection fair across devices and graphics settings? |
| [Extraction](modes/extraction.md) | Does the group have a credible reason to leave early? |
| [Survival](modes/survival.md) | Can a depleted group recover without duplicating resources? |
| [Team-based](modes/team-based.md) | Can a team recover from uneven rosters and role loss? |
| [Local multiplayer](modes/local-multiplayer.md) | Does every seat retain its own controls, information and saves? |

For a camouflage party game combine party, PvP, asymmetric and hide-and-seek. Compare the same hiding spot in each view, reveal it with a limited action and swap roles. For a [cooperative horror](../horror/subgenres/cooperative.md) salvage game combine cooperative and extraction. Test a carrier and guide with separated information, a changing threat and an early departure. Treat reference games as evidence for mechanics, never as asset sources.

## Open only the needed implementation guides

- Connect a group with [lobbies](lobby.md), optional [matchmaking](matchmaking.md), [session transitions](sessions.md) and [shared pause](../screens/pause/multiplayer.md).
- Decide [architecture](architecture.md), [network behavior](networking.md), [replication](replication.md) and when [prediction](prediction.md) improves responsiveness. Skip networking for couch-only play.
- Define [communication](social.md), [voice](voice-chat.md), [spectators](spectator.md), [fairness](fairness.md) and [moderation](moderation.md) for applicable audiences. When conversation is central in a Steam co-op or party game, use Steam Voice first and provide non-microphone pings. Keep live microphones separate from character voice production.
- Compare [infrastructure](infrastructure.md) and [cost](costs.md). For Steam minimize recurring costs with existing [Steamworks features](platforms/steam.md) first. Identify the concrete unmet requirement before proposing a server. Ask before new service integration, paid work or external actions.
- Pick the actual engine, [Unity](engines/unity.md), [Unreal](engines/unreal.md), [Godot](engines/godot.md) or [custom](engines/custom.md). Combine with relevant [Steam](platforms/steam.md), [Epic Online Services](platforms/epic.md), [web](platforms/web.md) or [mobile](platforms/mobile.md) constraints. Check the installed versions before using provider APIs.
