import json
from pathlib import Path
import tempfile
import unittest

import dashboard
import game_checks
import principles


class Experiments(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name) / "docs/game"
        self.root.mkdir(parents=True)
        (self.root / "progress.md").write_text("- Genre: puzzle")
        self.path = self.root / "principles.json"
        self.item = dict(id="gate", principle="fun-and-decisions", state="proposed",
                         situation="One <route>", experiment="Move gate", signal="Choices vary")

    def save(self):
        self.path.write_text(json.dumps([self.item]))
        return [r for r in game_checks.inventory(self.root) if r[0] == "Design experiments"]

    def test_sources(self):
        for path in principles.GUIDES.glob("*.md"):
            if path.stem != "index":
                self.assertTrue(all(principles.source(path.stem)), path.name)
        for invalid in ("../workflow/audit", "unlisted", "index"):
            with self.assertRaises(ValueError):
                principles.source(invalid)

    def test_proposal_and_attribution(self):
        original = list(game_checks.inventory(self.root))
        self.assertEqual(self.save(), [])
        self.assertEqual(original, list(game_checks.inventory(self.root)))
        dashboard.generate(self.root)
        html = (self.root / "dashboard.html").read_text()
        for text in ('href="#principles"', 'id="principles"', "Sid Meier", "Civilization",
                     "One &lt;route&gt;", "Move gate", "outside checklist totals"):
            self.assertIn(text, html)
        self.assertNotIn("principle.gate", html)

    def test_commit_and_reopen(self):
        self.item.update(state="committed")
        self.assertEqual(self.save()[0][3], "Missing")
        self.item.update(build="v2", decision="drop", observed="Same route", evidence="file:run.txt")
        self.assertEqual(self.save()[0][3], "Needs verification")
        self.item.update(reason="No change in choices")
        proof = self.root.parent.parent / "run.txt"
        proof.write_text("Observed second run")
        self.assertEqual(self.save()[0][3], "Verified")
        proof.unlink()
        self.assertEqual(self.save()[0][3], "Needs verification")

    def test_duplicate_and_invalid_state(self):
        self.path.write_text(json.dumps([self.item, self.item]))
        with self.assertRaises(ValueError):
            principles.load(self.root)
        self.item.update(state="approved")
        with self.assertRaises(ValueError):
            self.save()
