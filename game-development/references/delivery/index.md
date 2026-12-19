# From local build to end of service

Start with the player's intended route to the game. Follow the [dashboard workflow](../workflow/delivery.md) for scope, evidence and release review. A public offline game needs a basic marketing and support plan. A private online test still needs service and shutdown plans. Resolve unknown scope before excluding work. Read only the relevant guides.

| When | Guide | Evidence to keep |
| --- | --- | --- |
| All projects · `delivery.build` | [Build and export](builds.md) | Reproducible recipe, artifact identity and target run |
| Public · `delivery.submission` | [Channel submission](submission.md) | Current requirements, reviewed package, delivery status and recovery route |
| Public · `delivery.acquisition` | [Audience and demo](acquisition.md) | Audience hypothesis, listing, reach and evaluation plan |
| Public support · `delivery.operations` | [Operations](live-ops.md) | Support route, baseline, halt conditions and recovery rehearsal |
| Online · `delivery.online` | [Online play](online.md) | Authority, compatibility, capacity and recovery tests |
| Online · `delivery.preservation` | [Service shutdown](preservation.md) | Access matrix, restorable archive and tested fallback |

Keep the short result in the project's existing evidence records. Link the relevant build, target, check, observed result and remaining gap. Reuse a record during development only if its inputs, dependencies and behavior are unchanged. For each release candidate repeat the critical player journey, real-device checks and package checks, then obtain fresh owner approval under [release review](../quality/release.md). Name the exact candidate and channel. Prior approval cannot authorize a replacement artifact.

An internal result does not change a store, service or player account. Distinguish permission to test locally, upload privately, submit for review, publish, contact players and alter live data. Obtain separate explicit approval for costs and for external publication. Use existing authorization within its scope. Ask about the next unresolved decision only. Keep missing permissions or hardware visible and continue independent work.
