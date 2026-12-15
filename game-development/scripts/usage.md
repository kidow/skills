# Optional local helpers

The [pixel export checker](../references/pixel-art/validation.md) additionally requires Pillow. It reads static PNGs and a family profile without editing assets. The project helpers below use only the standard library.

Use Python 3.9+ with the standard library. Run from the game root with the actual absolute path to this skill in place of SKILL_DIR. Inspect existing records first. The dashboard command writes HTML. Initialization and review-sync write only with --write. Avoid writes during read-only review. Initialization preserves existing files and refuses symlinked record directories.

    python3 SKILL_DIR/scripts/game.py init-project
    python3 SKILL_DIR/scripts/game.py init-project --write
    python3 SKILL_DIR/scripts/game.py check-progress
    python3 SKILL_DIR/scripts/game.py dashboard
    python3 SKILL_DIR/scripts/game.py audit-project
    python3 SKILL_DIR/scripts/game.py simulate-economy --base 10 --factor 2 --rate 1 --balance 70 --count 3
    python3 SKILL_DIR/scripts/game.py validate-assets assets.json
    python3 SKILL_DIR/scripts/game.py release-check dist/
    python3 SKILL_DIR/scripts/game.py review-sync --write
    python3 SKILL_DIR/scripts/game.py digest docs/game/proof/menu.png

## Local dashboard

After verifying the two launch paths, add one line each to progress.md using the labels "- Play:" and "- Debug:". Supply distinct complete loopback HTTP URLs for web previews or plain instructions for native builds. For example, use "- Play: http://localhost:8000/play/" and "- Debug: http://localhost:8000/dev/" only if these routes actually exist. The dashboard does not start servers, execute commands or enable debugging in a release build. Replace stale URLs with an explanation when previews are unavailable.

The dashboard embeds UTF-8 Markdown documents under docs/game/ recursively. Use topic folders such as narrative, characters, levels, balance and art. Root-level records are grouped by filename. For existing documents elsewhere in the project, maintain an optional docs/game/library.json mapping category names to lists of individual project-relative Markdown paths, for example {"Design":["docs/GDD.md"],"Audio":["sound/cues.md"]}. Never include private credentials or symlinked paths. The snapshot contains the full text of each included document. Keep it private and out of release bundles.

Expand a category and document to read it offline or open the original. Basic headings and preformatted text are supported. Raw HTML and embedded scripts stay inert. Regenerate after additions, edits, moves or deletions. Fix missing explicit paths before regenerating.

After each development task update [progress.md](../references/templates/records.md), run review-sync --write when configured and render dashboard even if review items remain pending. Open docs/game/dashboard.html directly in a browser. Refresh the browser after regeneration. This offline snapshot reads progress.md and the latest review.json in docs/game. It never contacts a service or runs verification. Use the timestamp to identify old snapshots. Edit the records rather than the generated HTML. A preexisting unrelated dashboard is preserved.

## Asset gallery

Group music, effects, animation and graphics by review family. Include approved media files in each family's references. The gallery pairs them with candidates, recorded status and available proof. Use animated GIF, APNG, WebP or a browser-compatible video for motion. For sprite sheets or engine-only formats, attach a rendered clip as review proof. Use a playable audio export for unsupported codecs. Open the original for native-size inspection.

Media links are local and relative to the dashboard. Keep the project tree together. Run review-sync before regeneration, since status reflects the last recorded review. Missing or unsupported sources cannot establish visual or audio approval.

## Agent-managed consistency checks

For every game the agent creates docs/game/review.json from the actual project layout, keeps it in version control and updates it after each relevant change. Do not ask the owner to maintain the file. For example:

    {
      "families": {
        "icons": {
          "references": ["docs/game/art-direction.md", "refs/scene.png", "refs/icon.png"],
          "sources": ["assets/icons"]
        }
      }
    }

Include approval records and sample files as references. Use separate families for distinct rules. List non-overlapping source files or directories relative to the project root, including text, audio, exported assets and files with embedded art where applicable. Keep inventory and proof files outside scanned folders. Compare coverage against the actual project tree on resume. The tool discovers new files inside declared directories only.

Run review-sync --write after changes. This is an explicit rescan, not a background watcher. Pending rows are written before returning exit status 1. New files, changed files and changed references require fresh checks. For changed references obtain owner approval before adopting new standards. Review removed rows for broken dependencies and preserve the decision in project history before deleting retired rows. Renames appear as removal plus addition.

After actual review fill each item's checks with one object per applicable rule, for example {"rule":"Outline","observed":"1 px at native size","passed":true}. Attach proof as an object mapping relative comparison and runtime evidence paths to SHA256 strings from digest. Only set status to Verified after all comparisons pass. Preserve snapshot. Never refresh a hash to bypass review. Changed or missing proof reopens the row. Keep earlier revisions in version control.

Run review-sync without --write for a read-only check. release-check also requires the review to pass. The tool verifies recorded fields and hashes only. The agent must still inspect actual content, explicit approvals and rule coverage. If Python is unavailable, use equivalent file hashes and review records manually.

For existing records use the manual [templates](../references/templates/records.md) or adapt a separate checklist. check-progress prints the record and flags missing Goal, Stage, Evidence, Last test and Next fields in the generated format. It cannot confirm that claims match the current build. audit-project checks coverage of the 32 prompts in [audit](../references/workflow/audit.md), not implementation quality. For each generated row set the middle field to Verified or N/A and provide evidence or a reason in the last field. Keep other statuses open. Do not put a pipe in evidence. Compare prompt versions before reusing a checklist.

For release-check pass the complete exported directory or a single self-contained package. A directory digest covers sorted relative file names and content hashes, including nested files. Symlinks are rejected. Keep records outside the export. Replace PENDING on the SHA256 line with the printed candidate digest after verifying the candidate. Recheck both audit.md and release-checklist.md when the build changes. Both must be complete.

Use file:reports/playtest.md for a local evidence file relative to the working directory. Missing and empty file references fail. Plain text remains a human-reviewed observation, not a validated path. Provide a specific reason for each N/A. Release rows require Verified. The tool cannot judge evidence quality, sign an artifact or authorize publication.

For validate-assets supply a JSON array of records like [{"id":"tile","path":"art/tile.png"}]. Paths are case-sensitive relative to the manifest directory. It checks unique IDs, containment, existence and nonempty files. It cannot infer undeclared dynamic references or detect licensing issues.

simulate-economy uses one initial producer at the given rate per second. Each new producer adds that rate. First price is base and subsequent prices multiply by factor. It buys immediately when affordable without rounding, caps or boosts. Compare outputs to actual rules before drawing conclusions. Exit status 0 means the requested mechanical check passed, 1 means incomplete evidence or invalid data, and 2 indicates argument errors.
