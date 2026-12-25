# Distribution and notices

Record each adopted file in docs/game/asset-library.json. Use the [sourcing example](sourcing.md) with a provenance object. Keep the original, notice (local evidence of terms and date) and credits as project-relative paths. Keep credentials and private download links out of all records. Use canonical HTTPS pages without query strings or fragments.

## Separate rights

- Record commercial clearance for the actual game and targets. Confirm embed or synchronization rights including browser delivery. Do not adopt if clearance is unknown.
- Set modification to whether changes are allowed, and modified to whether this copy was changed. If modification is prohibited, use only an authorized unaltered version. Check format conversion explicitly.
- Set redistribution for permission to redistribute the raw asset under the recorded conditions. Set public_repository for permission to put the actual files in the public project. A public copy requires both. Check the chosen repository license and preserve separate notices.
- Set attribution for required public credit. Always record credit text internally. For non-CC0 grants record obligations and an owner approval reference or the [delegated Godot code review](../engines/godot-imports.md#notice-only-code). Include full license text and other materials where required. A permission flag alone cannot prove compliance.

## Restricted originals

Search for a redistributable alternative first. If still necessary explain the limitation, maintenance burden and proposed storage. Obtain explicit approval before adoption. With public_repository false record alternative (why the substitute failed), approval, restore (authorized retrieval and version verification steps) and private_check (observed exclusion and clean restore result).

Keep restricted files in an authorized private location. Restore to ignored local paths for builds only if permitted. In a public repository keep only permitted metadata and restoration instructions. Check tracked and staged paths, exports, archives, LFS, generated previews, caches and CI artifacts. An ignore rule does not protect a tracked file. Stop public release on suspected leakage and escalate without rewriting history. Never transfer licensed originals to teammates without permission.

## Notices and verification

Dashboard refresh generates docs/game/THIRD_PARTY_NOTICES.draft.md from adopted assets only. Treat this as an internal working list. It excludes candidates and private restoration notes. Edited drafts are preserved and flagged for manual reconciliation. Keep final notices elsewhere. Preserve existing credits and merge reviewed text into the shipped notices or game credits. Do not ship the draft.

For required attribution provide credits (a local UTF-8 copy of the actual shipped text) and credit_check (build, location and observed comparison). The check looks for the recorded credit with normalized whitespace. Compare the visible in-game credits, legal notices and actual package manually before release, including third-party content outside the library. Record gaps under the rights audit. Recheck after edits. The helper verifies declared evidence only and does not inspect Git visibility, license validity or the running game.
