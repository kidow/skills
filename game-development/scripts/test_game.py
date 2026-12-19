"""Run with python3 -B -m unittest discover -s game-development/scripts."""
import io
import json
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import game


class ReleaseChecks(unittest.TestCase):
    def setUp(self):
        capture = redirect_stdout(io.StringIO())
        capture.__enter__()
        self.addCleanup(capture.__exit__, None, None, None)
        self.build = game.AUDIT.parent

    def test_nested_asset_changes_invalidate_digest(self):
        original = game.file_digest
        before = game.candidate_digest(self.build)
        with patch.object(game, "file_digest", side_effect=lambda p:
                          "0" * 64 if p == game.AUDIT else original(p)):
            self.assertNotEqual(before, game.candidate_digest(self.build))

    def test_placeholder_or_missing_file_is_not_evidence(self):
        for evidence in ("-", "TODO", "file:missing-proof-do-not-create.log"):
            with self.subTest(evidence=evidence), self.assertRaises(ValueError):
                game.check("- test | N/A | " + evidence, ["test"])

    def test_progress_requires_next_step(self):
        record = "- Goal: ferry\n- Stage: alpha\n- Evidence: run 1\n- Last test: scene A"
        with self.assertRaisesRegex(ValueError, "Next"):
            game.progress(record)
        game.progress(record + "\n- Next: scene B")

    def test_release_requires_audit_and_matching_build(self):
        rows = game.prompts()
        digest = game.candidate_digest(game.AUDIT)
        release = game.checklist("SHA256 " + digest, game.RELEASE).replace(
            "Open | PENDING", "Verified | local observation")
        audit = game.checklist("audit", rows)
        records = {"release-checklist.md": release, "audit.md": audit}
        with patch.object(game, "review_sync") as review, patch.object(game, "prompts", return_value=rows), patch.object(
                game.game_checks, "read", lambda p: records[p.name]), patch.object(
                game.game_checks, "require") as checks, patch.object(game.candidate, "require") as proof:
            with self.assertRaisesRegex(ValueError, "checks require attention"):
                game.release(game.AUDIT)
            records["audit.md"] = audit.replace("Open | PENDING", "Verified | observed")
            game.release(game.AUDIT)
            review.assert_called_once_with(False)
            checks.assert_called_once_with(game.ROOT)
            proof.assert_called_once_with(game.ROOT, digest)
            with self.assertRaisesRegex(ValueError, "digest"):
                game.release(self.build)

    def test_review_changes_are_scoped(self):
        old = {"logo": {"sha256": "a", "references": {"rule": "v1"}}, "bg": {"sha256": "b"}}
        reviewed = {p: dict(snapshot=value, status="Verified") for p, value in old.items()}
        for change in ({"sha256": "c"}, {"references": {"rule": "v2"}}):
            rows = game.reconcile({**old, "logo": {**old["logo"], **change}}, reviewed)
            self.assertEqual(rows["logo"]["status"], "Pending")
            self.assertEqual(rows["bg"]["status"], "Verified")
        rows = game.reconcile({"new": old["bg"]}, reviewed)
        self.assertEqual(rows["logo"]["status"], "Removed")
        self.assertEqual(rows["new"]["status"], "Pending")
        self.assertEqual(game.reconcile(old, rows)["logo"]["status"], "Pending")

    def test_review_requires_matching_evidence(self):
        record = {"families": {"test": {"references": ["baseline"], "sources": ["item"]}}}
        snapshot = {"item": {"family": "test", "sha256": "before"}}
        row = {"snapshot": snapshot["item"], "status": "Verified",
               "checks": [{"rule": "palette", "observed": "matched", "passed": True}],
               "proof": {"comparison": "original"}}
        record["items"] = {"item": row}
        with patch.object(game, "review_snapshot", return_value=snapshot), patch.object(
                Path, "read_text", side_effect=lambda **kw: json.dumps(record)), patch.object(
                game, "local_path", return_value=game.AUDIT), patch.object(
                game, "file_digest", return_value="original") as digest:
            game.review_sync(False)
            digest.return_value = "changed"
            with self.assertRaisesRegex(ValueError, "need review"):
                game.review_sync(False)
            digest.return_value = "original"
            row["checks"][0]["observed"] = "not tested"
            with self.assertRaisesRegex(ValueError, "need review"):
                game.review_sync(False)
            row["checks"][0]["observed"] = "matched"
            row["checks"][0]["passed"] = False
            with self.assertRaisesRegex(ValueError, "need review"):
                game.review_sync(False)


if __name__ == "__main__":
    unittest.main()
