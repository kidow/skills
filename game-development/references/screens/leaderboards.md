# Results, records and standings

Reuse the [screen inventory](index.md), approved typography and input conventions. Inspect comparable screens on the target device. Design only surfaces justified by the [record rules](../systems/leaderboards.md).

- **Personal best:** show the current attempt, prior best and signed improvement with units. For a time falling from 65 to 62 seconds show “3 s faster”. Distinguish first valid completion, tie, improvement and ineligible attempt. Keep retry available during saving or network delay when safe. Avoid replaying celebrations on reload.
- **Shared standings:** show metric, direction, mode, rules, period and last refresh. Offer supported views such as top, friends and around me. Keep the player's row discoverable outside the current page. Avoid counting a pinned copy twice. Preserve focus and scroll when returning from details.
- **Rated play:** explain placement status, visible tier, progress and result changes without exposing hidden MMR. Distinguish provisional standings, finalized ranks and claimed rewards. Link eligibility and appeal rules.

Use the same rank and tie conventions as the authoritative source. For a percentile label define the population and direction. With four eligible players and two strictly lower scores, “ahead of 50%” is precise. Suppress unsupported estimates when only a top page is available.

Handle signed out, offline, no entries, no friends, unranked, pending, rejected, stale, rate limited and unavailable states. Give a safe next action. Never display a pending score as accepted. Support privacy-safe aliases and missing avatars. Apply existing moderation and blocked-user policies.

Test tied rows across page boundaries, changing ranks during paging, last page, long names, localization, large text, keyboard and controller navigation, screen-reader order and reduced motion. Verify refresh does not announce every row, steal focus or hide the player. Keep cached results isolated by account.
