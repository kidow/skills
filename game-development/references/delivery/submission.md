# Move a candidate through one release channel

Follow [distribution](../publishing/index.md) for the selected channel. A direct public download or browser deployment also needs a release route. For each platform and territory record the official source and check date, requirement, responsible person, deadline, evidence and remaining action. Account-specific requirements take precedence over examples here.

## Prepare the release without publishing it

1. Work backward from the proposed launch time and time zone. Account enrollment, rights, age ratings, required testing windows, listing review, package review and a rejection buffer can have different owners. Resolve the slowest prerequisite before promising a date. Show unknown lead times explicitly.
2. Map the game, demo and test channel to the correct identifiers, signing owner, build numbers and save namespaces. Confirm who can pause rollout or issue a hotfix. Require separate authorization for spending and external actions. Leave agreements, identity checks and declarations with the authorized account holder.
3. Reconcile the [listing](../marketing/store.md), localized copy, screenshots, pricing, supported devices, controller claims, accessibility, network needs, purchases, privacy disclosures and [content review](../compliance/review.md) with the candidate. Remove promises that the build cannot demonstrate.
4. Prepare reviewer instructions from a clean profile. Include the route to restricted content, expected first-run prompts, test purchases or account access through the channel's secure mechanism, support contact and known limitations. Keep credentials and private review messages out of the dashboard.
5. Link the [tested artifact](builds.md), owner decision and exact destination. Track local readiness, private distribution, submitted review, approval, scheduled visibility and observed availability separately. A plan can be complete while external delivery is still pending.

## Rehearse delivery

| Channel | Preparation and private check | Failure to exercise |
| --- | --- | --- |
| [Steam](../publishing/desktop.md) | Map depot contents, launch options, redistributables and private branch to the chosen package. Install through a clean client and confirm the build ID. | Wrong depot, missing runtime, controller prompt mismatch, cloud conflict or offline restart |
| [Epic Games Store](../publishing/desktop.md) | Match the intended sandbox, artifact, offer and entitlement. Verify a test account can acquire, install and launch the intended edition. | Wrong environment, access denied or stale offer mapping |
| [Google Play](../publishing/mobile.md) | Confirm application identity, version, signing responsibilities and intended track. Test the store-delivered device variant and an upgrade from a supported install. | Missing device resources, interrupted update or unrecognized entitlement |
| [App Store](../publishing/mobile.md) | Check bundle identity, capabilities, archive, provisioning, privacy information and selected reviewed build. Exercise the approved test route on a device. | Cold launch without a session, interrupted purchase or restore after reinstall |
| [ONE store or Apps in Toss](../publishing/korea.md) | Follow the selected channel's current SDK, identity, review and billing steps. Exercise return from the host or payment screen. | Duplicate callback, lost focus or unsupported host version |
| [Web or itch.io](../publishing/web.md) | Stage the actual archive or hosted output under the final base path. Verify the entry file, headers, frame permissions and old cache upgrade. | Stale entry file, blocked storage, missing compressed asset or audio blocked before input |

For another storefront or console use its current authorized documentation. Record unavailable developer access as a gap. Keep restricted specifications and credentials outside shared reports.

## Decide and recover

- On rejection, preserve the requirement, build and minimal reproduction. Identify a metadata correction versus a binary change. Recheck the affected claim or repeat the full candidate review for any rebuilt package. Link the replacement submission to the original.
- Before launch, verify no unintended automatic publication, region, price, date, branch or audience. Obtain explicit publication approval for the reviewed build and scope. Keep the previous distribution identifier and a save-compatible recovery path.
- After authorized publication, check visibility, acquisition, version, first play, save and restart through the real channel. Record what remains unobserved. On a mismatch halt expansion within granted authority and use [incident response](live-ops.md). Keep the support route and status message ready.
