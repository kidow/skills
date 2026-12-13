# Milestone and release verification

At each major milestone run the full in-scope [player journey](e2e.md) and [regression suite](regression.md). Reconcile required [screens](../screens/index.md), [settings](../settings/index.md), genre risks, previous defects and target environments. Map each required scenario to evidence or an explicit open gap.

For a release candidate use the exact exported artifact. Verify fresh install, upgrade from a supported version, cold and warm launches, offline behavior, interruption, save continuity and recovery. Check [shipping boundaries](../engineering/debugging.md) outside the editor. Repeat affected tests for rebuilt packages.

Follow the [release report and approval rules](../quality/release.md) for issue priority, target-specific evidence and distribution decisions. Missing required coverage keeps the milestone open. Do not treat an internal pass as permission to publish.
