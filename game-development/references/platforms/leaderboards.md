# Online leaderboard delivery

## Decide the trust boundary

For a friendly board, evaluate native services first. Check identity, eligible mode, score bounds, duration, supported build and duplicate submissions. Explain residual uncertainty if results originate on the client. Do not promise verified standings based on client checks.

For rewards or promotion, accept only outcomes verified by a trusted authority, such as authoritative match results or independent replay validation against the same deterministic rules. Require sufficient evidence for each result. Platform acceptance alone does not prove valid play. Keep unverifiable entries out of consequential standings. If verification needs a new server, show costs and support obligations and ask before adoption. Offer personal records or an unranked board while unresolved.

## Match provider semantics

Check current official SDK and storefront documentation before implementation and submission. Record environment, IDs, supported score range and units, sorting, update policy, time windows, audience, tie handling, paging, limits and moderation capabilities. Document any mismatch with the [catalog](../templates/leaderboard-catalog.md) before promising a feature.

| Provider | Checks |
|---|---|
| [Steamworks](https://partner.steamgames.com/doc/features/leaderboards) | Verify board lookup, sort direction, display type, keep-best versus forced updates, upload result and downloads around the player. Trusted writes require a server path. |
| [Google Play Games Services](https://developer.android.com/games/pgs/leaderboards) | Check project and tester access, numeric formatting, score ordering, social scope and provider-defined daily, weekly and all-time windows. Compare rollover times with the intended season. |
| [Apple Game Center](https://developer.apple.com/documentation/gamekit/gkleaderboard) | Verify authentication, board identifiers, classic or recurring schedules, eligible score range, player scope and entry retrieval in the target environment. |
| Web, standalone or cross-store | Inspect host services first. Define identity linking and duplicate-account policy before combining populations. Keep separate boards if identity or scoring cannot be reconciled. |

## Submission and readback

1. Commit the result with attempt or match ID, player, board, rules version, period, score and required evidence. Keep development, test and production records isolated. Never ship privileged credentials.
2. Track local, pending, accepted, rejected and expired states. Bind retries to the original account and period. Define whether offline results are eligible. Never move a late result to the next period implicitly.
3. Use idempotent writes. After ambiguous responses reconcile against provider state before retrying. Bound retries and respect provider limits. A successful upload may leave a better previous score intact. Read back the actual entry before claiming a rank.
4. Scope caches and cursors by account, audience, board and snapshot. Invalidate on sign-out. When a provider lacks snapshots, refresh changed pages and avoid promising exact live cutoffs.
5. Define public name policy, reporting, review, removal, appeal and data retention. Restrict evidence to authorized reviewers. Follow existing privacy and publication approval rules.

Test on isolated accounts with two clients. Cover a tie, worse resubmission, lost acknowledgement, offline reconnect twice, account switch, invalid result, stale page and service outage. Verify persistence after relaunch. When access is missing, run contract tests with a fake provider and mark native verification pending. Continue independent work and request only the missing check before milestone completion.
