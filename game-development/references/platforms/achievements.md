# Achievement delivery by platform

At scope selection and again before submission, verify current official requirements for each storefront, product type, SDK version and release environment. Record dated links, obligations, exceptions and unknowns. Check cross-store parity before choosing different sets. Distinguish required features from optional guidelines. Use authorized partner documentation for restricted platforms.

| Target | Verify and exercise |
|---|---|
| [Steamworks](https://partner.steamgames.com/doc/features/achievements) | Match App ID and published API names. Wait for valid user stats, apply unlocks with SetAchievement, call StoreStats and inspect callbacks. Verify persisted state after relaunch. |
| [Google Play Games Services](https://developer.android.com/games/pgs/achievements) | Match project, tester identity and achievement IDs. Choose standard or incremental definitions. Check step units, visibility and current quality requirements. Avoid replaying increments after a timeout. |
| [Apple Game Center](https://developer.apple.com/documentation/gamekit/gkachievement) | Verify authentication, identifiers, progress percentages, hidden metadata, completion banners and test environment. Check how a second device sees completion. |
| [Epic Games Store](https://dev.epicgames.com/docs/epic-games-store/requirements-guidelines/distribution-requirements/requirements-overview) | Check applicable achievement parity requirements and exceptions, configured definitions, deployment, sandbox and storefront visibility. |
| Web or standalone | Check the host SDK first. If none applies, document device or account scope, persistence limits, storage denial and recovery. Do not introduce a backend solely for badges without a scope decision. |

## Sync contract

1. Map stable internal IDs to provider IDs by build environment in the [catalog](../templates/achievement-catalog.md). Validate missing, duplicate and orphaned mappings, localized text, icon specifications, hidden flags and thresholds. Keep test and production identities separate.
2. Bind pending work to the originating profile, provider account and environment. Never assign anonymous progress to the next login without a defined linking policy. Stop delivery on sign-out and reload remote state on account changes.
3. Persist unlock intent before sending. Track pending, confirmed and failed delivery. Retry transient failures with bounded backoff. On ambiguous responses, read back before retrying. Surface configuration errors for repair. Keep offline play available where supported.
4. Reconcile permanent earned flags under the agreed authority policy. Use maximum only for comparable monotonic snapshots. Merge distinct discoveries by ID and deduplicate independent contributions by event ID where supported. Never sum overlapping snapshots or blindly resend increments. Keep repeatable and seasonal counters separate.
5. Separate provider confirmation from the game reward ledger. Verify entitlement before granting anything valuable. A remote unlock, reinstall, rollback or second callback must never duplicate a reward. Define new-game, reset and old-save behavior independently of provider persistence.

## Release evidence

Exercise a clean test account, offline earn and reconnect twice, closure between send and acknowledgement, device conflict, account swap, old-save import and unavailable service. Verify both the game and provider after restart. Use isolated test accounts for resets. Never clear player achievements for testing.

Record build, SDK, environment, expected and observed state, failed mappings and evidence without credentials. When access is missing, test the adapter with a fake service, mark native verification pending and continue independent work. Request only the missing check before signing off the affected milestone. Follow existing approval rules for external changes.
