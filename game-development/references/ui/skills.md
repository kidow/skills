# Skill trees and upgrades

Start from the [progression graph](../systems/progression.md). Decide whether a tree, tier list or next-upgrade card best explains choice. Model stable node IDs, prerequisite groups, exclusions, maximum ranks, point costs, refunds and any irreversible decisions. Detect unintended cycles, missing dependencies and unreachable nodes before layout.

- Render available, locked, previewed, learned and maxed states with text or shape and distinct edge styles. Highlight the path to a selected goal. For a locked node name the missing requirement and offer navigation to it.
- Use a deterministic traversal order for keyboard and controller. Support recenter, zoom or a compact list for large graphs. Search should reveal the path and preserve the selected node when cleared. Keep names and search keywords localized.
- Preview the whole build change, remaining points and downstream losses. Validate against current state before apply. Explain refund cost and dependent resets. Keep pending changes separate from committed progress.

Example: C needs A **or** B, plus two points. Removing A while B is learned must preserve C. Test the same edit without B, abandoning the preview, spending the last point and restoring an older save. Verify search with synonyms and no results. [Diablo IV patch notes](https://news.blizzard.com/en-gb/article/24266869/diablo-iv-patch-notes-2-6) document skill-tree keyword search fixes, a useful regression lead.
