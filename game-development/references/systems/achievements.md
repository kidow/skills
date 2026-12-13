# Achievement design

## Decide during planning

1. Identify what players might enjoy discovering, mastering or revisiting. Check [distribution requirements](../platforms/achievements.md) for each target before offering omission. Distinguish permanent accomplishments from repeatable quests, progression gates and leaderboards.
2. Reuse [market research](../discovery/market.md) and search current public sources before drafting. Compare close peers by loop, audience, length and platform. Include a contrasting example when useful. Inspect actual lists, unlock conditions, public completion rates and player complaints about grind or missed opportunities. Look for games that succeed without achievements too.
3. Cite links, platform, observation date, edition, DLC and known population differences. Compare first meaningful success, ending and optional mastery within each game. A rare unlock may reflect low participation, new content or a bug. Never infer difficulty or abandonment from a percentage alone. Mark unavailable rates unknown and separate estimates from observations.
4. Recommend omission, deferral, native presentation, in-game tracking or both. For a short experiment with no lasting goals, a results screen may suffice. For a browser game, weigh repeat play against storage loss and account costs. Record the rationale and a revisit trigger. Stop here if omitted.
5. Show the proposed list, omissions and reasons together. Explain count, distribution across stages, expected effort and production cost from the actual game. Decide routine details independently. Ask one unresolved consequential question at a time about missability, material rewards, difficulty restrictions or scope conflicts. Explain the consequence and recommend an alternative. Preserve existing scope and approval rules. No extra full-list approval is required.

## Build a varied set

Map candidates to the player journey. Keep entries that encourage distinct experiences. Predict when a typical player will encounter each and how a completionist could recover it. Avoid fixed quotas.

| Purpose | Example | Design check |
|---|---|---|
| Learning and milestones | Complete a first delivery, finish a chapter | Recognize meaningful decisions. Avoid a popup for every tutorial click. |
| Mastery and efficiency | Solve a board in six moves | Define undo, hints, assists and retries. Offer quick restarts. |
| Exploration and collection | Visit every base-game garden | Count unique IDs and expose missing areas without revealing secrets. |
| Experimentation and humor | Finish a route using only ferries | Verify an alternate route exists. Avoid rewarding sabotage or repeated intentional losses. |
| Cumulative and idle | Produce a lifetime total across resets | Define prestige, imports and offline production. Estimate time at actual production rates. |
| Story and secrets | Discover a hidden ending | Hide spoilers and provide a replay path for exclusive branches. |
| Social play | Complete a cooperative objective | Check participant credit, matchmaking availability and service retirement. |
| Completion | Earn all base-game badges | Freeze the eligible set, exclude itself and check for dependency cycles. |

Prefer replayable opportunities. Flag one-save lockouts, expiring events, paid requirements, extreme randomness and restrictions on accessibility features before implementation. Explain any approved restrictions before players commit. Keep optional challenges off the mandatory path. Evaluate recognition alone first. Model any currency or unlock through the [economy](economy.md) and check that its reward cannot be its own prerequisite.

## Implement and maintain

Use the [catalog](../templates/achievement-catalog.md) as the shared contract. Evaluate committed gameplay events independently of menus and telemetry. Define the authoritative profile, save or run, counter reset, qualifying rules and irreversible unlock boundary. Persist earned state, reward receipt and pending platform work together or use recoverable idempotent steps. Derive [presentation](../screens/achievements.md) from that state.

Test each rule just below, at and beyond its threshold, including a jump over it, a disqualified attempt and a duplicate event. Prove a valid path through each dependency using reachable game states. Play representative paths on the target build. Reuse parameterized cases and keep evidence under the existing test policy.

After launch, compare eligible starts, unlocks and time to unlock where approved data exists. Investigate unexpected gaps with reproduction and player feedback before changing thresholds. Version rule changes, preserve earned status, define backfill from reliable evidence and retest old saves. Review retired modes, new platforms and DLC separately.
