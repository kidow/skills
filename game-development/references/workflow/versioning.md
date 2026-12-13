# Game versions and change history

Apply this policy to the game being developed. Inspect the project manifest, engine export settings, build automation, tags and changelog first. Preserve the existing convention and source of truth. If they conflict, resolve the discrepancy with the owner before changing a published version.

## Default for a new game

- Start the initial playable scope at 0.1.0. Do not bump it again merely for finishing the first build.
- For each subsequent accepted player-facing feature, increase the minor number and reset the patch number. For example, adding a map changes 0.1.2 to 0.2.0.
- For an independently verified bug fix or tuning change without a new feature, increase the patch number. For example, fixing a save error changes 0.2.0 to 0.2.1.
- Combine changes released as one unit under the highest applicable increment. Do not increment for each review revision, test run, documentation edit or rebuild. Use a distinct build ID for each artifact.
- Reserve 1.0.0 for the owner's first full release. Prepare and verify the intended version before freezing the candidate. Never relabel the tested binary after sign-off. After launch, use a major increment for incompatible changes to established compatibility guarantees and document the migration.

## Apply once and verify

1. Identify the accepted feature or issue ID and last recorded version. Check whether this change is already recorded before incrementing, including on session resume.
2. Update the authoritative version and derive other displays from it. Keep store build counters, save schema versions and procedural generator versions independent. Verify platform-specific build requirements separately.
3. Append a dated entry to the existing change history or docs/game/changelog.md with version, change ID, player-visible effect, compatibility impact and verification evidence. Distinguish unreleased work from published builds. Draft public patch notes separately.
4. Update the single "- Version: 0.2.1" field in docs/game/progress.md with the actual version. Regenerate the dashboard. Check the game display, build metadata and change history against the same version. Retest changed artifacts and refresh stale evidence. Include records with the related local commit. Do not push, tag or publish without authorization.
