# Achievement catalog

Reuse the project's existing tracker or data definitions. Keep one authoritative record and link related UI, provider mappings and tests by stable ID. Use this only when [achievements](../systems/achievements.md) are in scope.

## Set summary

- Game, release, target platforms, intended experience and scope decision.
- Comparable game, source URL, observation date, edition, population if known, examples and observed rates. Record uncertainty, design implications and rejected ideas.
- Proposed mix, count, expected first unlock, completion effort, dependencies, exclusions and unresolved owner decisions. Label predictions separately from measured results.
- Shared policies for saves, account linking, offline play, resets, DLC, backfill and rewards. Record overrides per entry.

## Entry example

Illustrative puzzle game. Replace example values with project decisions. Leave unverified provider IDs pending.

| Field | Example |
|---|---|
| Stable ID and rule version | garden.three, rule revision 1. Keep the ID stable on compatible revisions. |
| Intent and player copy | Encourage exploration. “Garden Tour” — Visit three different gardens. |
| Trigger and eligibility | On committed garden entry, add a valid base-game garden ID to the profile set. Exclude previews and editor visits. |
| Condition and scope | Unique count >= 3 across sessions. Show up to 3. New runs retain the set. |
| Attainability | Four reachable gardens, all revisitable. No assist restriction. Estimate first unlock during chapter two. |
| Visibility and assets | Public. Use garden.tour title and description keys, locked outline and earned flower icon. |
| Reward and delivery | Recognition only. Show one toast on first earning. Suppress on migration. |
| Migration | Rebuild from saved visited IDs. Leave unknown visits uncredited. |
| Platforms | Local profile enabled. Steam API name pending verification. Track native state separately. |
| Proof | A, A, B stays at 2. C earns once. Revisit C, restart and reconnect twice without another award. Import four unique visits and verify immediate credit. |
| Status | Proposed. Link implementation, actual build evidence and remaining risks when available. |

For larger sets, store each condition once and derive the platform checklist and parameterized tests from it. Before release, reconcile counts by platform, validate prerequisite graphs and confirm every shipped entry has an obtainable path.
