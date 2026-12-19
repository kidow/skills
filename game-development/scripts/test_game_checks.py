import tempfile
import unittest
from pathlib import Path

import game
import game_checks as checks
import dashboard


class ChecklistTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.root = self.base / "docs/game"
        self.root.mkdir(parents=True)
        self.extra = self.root / "checklist.md"
        self.progress = self.root / "progress.md"

    def test_empty_and_hybrid(self):
        self.assertEqual(len(list(checks.inventory(self.root))), len(game.prompts()) + 17)
        self.progress.write_text("- Genre: Puzzle, horror + puzzle\n")
        dashboard.generate(self.root)
        html = (self.root / "dashboard.html").read_text()
        self.assertIn('href="#checklist"', html)
        self.assertEqual(html.count("<code>puzzle.design</code>"), 1)
        self.assertIn("horror.prototype", html)
        self.assertIn("Missing 61", html)
        self.progress.write_text("- Genre: <unknown>")
        self.assertIn("&lt;unknown&gt;", checks.panel(self.root))

    def test_all_guides(self):
        for guide in (checks.REF / "genres").glob("*.md"):
            self.progress.write_text("- Genre: " + guide.stem)
            rows = [r for r in checks.inventory(self.root) if r[0].startswith("Genre")]
            self.assertGreaterEqual(len(rows), 2, guide.name)
            self.assertTrue(all(r[1] and r[2] for r in rows))

    def test_reason_and_release(self):
        self.progress.write_text("- Genre: action")
        (self.root / "audit.md").write_text(game.checklist("Audit", game.prompts()).replace(
            "Open | PENDING", "Verified | review 3"))
        records = "- action.design | Verified | playtest 2\n- action.verification | Verified | replay 2\n"
        (self.root / "title-screen.json").write_text('{"mode":"direct"}')
        records += "- title | N/A | Owner approved direct - One tap practice, no menu choice\n"
        records += "".join(f"- title.{key} | Verified | build 3 run\n" for key in ("boot","research","return"))
        self.extra.write_text(records + "- story | N/A | TBD")
        with self.assertRaises(ValueError):
            checks.require(self.root)
        self.extra.write_text(records + "- story | N/A | Abstract target practice")
        checks.require(self.root)
        html = checks.panel(self.root)
        self.assertIn("44 / 44", html)
        self.assertEqual(html.count("Abstract target practice"), 6)

    def test_scoped_recheck(self):
        path = self.base / "rules"
        path.write_text("before")
        answer = "Verified", "replay 3 @sha256:" + game.file_digest(path) + ":rules"
        self.assertEqual(checks.evaluate(self.root, answer)[0], "Verified")
        path.write_text("after")
        self.assertEqual(checks.evaluate(self.root, answer)[0], "Needs verification")
        self.assertEqual(checks.evaluate(self.root, ("Verified", "file:missing"))[0],
                         "Needs verification")
