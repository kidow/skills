# Optional local helpers

Use Python 3.9+ with the standard library. Run from the game root with the actual absolute path to this skill in place of SKILL_DIR. Never run initialization during read-only review. Inspect existing records first. Only init-project writes files. It skips existing files, refuses symlinked record directories and defaults to a preview.

    python3 SKILL_DIR/scripts/game.py init-project
    python3 SKILL_DIR/scripts/game.py init-project --write
    python3 SKILL_DIR/scripts/game.py check-progress
    python3 SKILL_DIR/scripts/game.py audit-project
    python3 SKILL_DIR/scripts/game.py simulate-economy --base 10 --factor 2 --rate 1 --balance 70 --count 3
    python3 SKILL_DIR/scripts/game.py validate-assets assets.json
    python3 SKILL_DIR/scripts/game.py release-check dist/index.html

For existing records use the manual [templates](../references/templates/records.md) or adapt a separate checklist. check-progress prints the current record. audit-project checks coverage of the 32 prompts in [audit](../references/workflow/audit.md), not implementation quality. For each generated row set the middle field to Verified or N/A and provide evidence or a reason in the last field. Keep other statuses open. Do not put a pipe in evidence. Compare prompt versions before reusing a checklist.

For release-check replace PENDING on the SHA256 line with the candidate digest printed on the first run. Record evidence for every release row after review. A complete record is a documentation check only. Review actual files, account requirements, device results, rights and approvals independently. A changed digest invalidates prior evidence. The script never uploads, signs or authorizes a release.

For validate-assets supply a JSON array of records like [{"id":"tile","path":"art/tile.png"}]. Paths are case-sensitive relative to the manifest directory. It checks unique IDs, containment, existence and nonempty files. It cannot infer undeclared dynamic references or detect licensing issues.

simulate-economy uses one initial producer at the given rate per second. Each new producer adds that rate. First price is base and subsequent prices multiply by factor. It buys immediately when affordable without rounding, caps or boosts. Compare outputs to actual rules before drawing conclusions. Exit status 0 means the requested mechanical check passed, 1 means incomplete evidence or invalid data, and 2 indicates argument errors.
