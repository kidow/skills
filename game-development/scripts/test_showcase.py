import json
from pathlib import Path
import tempfile
import unittest

import dashboard
import game_checks
import showcase


class ShowcaseTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name)
        self.root = self.project / "docs/game"
        self.root.mkdir(parents=True)
        (self.root / "progress.md").write_text("# Sample")
        self.path = self.root / "showcase.json"
        self.components = []
        for name in ("shield", "health"):
            (self.project / name).write_text("source")
            self.components.append(dict(id=name, sources=[name], states=["full"], uses=["HUD"],
                                        entry="http://localhost:5173/components/" + name, rules=["fill"]))
        self.data = dict(mode="shared", components=self.components)
        self.answers = {}
        self.rules = [("foundations", {"id": "fill"}, "Verified", "", "stamp")]
        self.quality = {"current": {"sha256": "a" * 64}}

    def inspect(self):
        self.path.write_text(json.dumps(self.data))
        return showcase.inspect(self.root, self.rules, self.quality, self.answers, game_checks.evaluate)

    def test_scope(self):
        for data in ({}, {"mode": "excluded", "reason": "TBD"}, {"mode": "shared"},
                     dict(mode="shared", components=self.components * 2)):
            self.data = data
            self.assertEqual(self.inspect()[0][2][0][2], "Missing")
        self.data = dict(mode="excluded", reason="Single sprite")
        self.assertEqual(self.inspect()[0][2][0][2], "N/A")

    def test_scope_of_rechecks(self):
        for _, stamp, rows in self.inspect():
            for key, *_ in rows:
                self.answers[key] = "Verified", "Runtime check 3 @input:" + stamp
        def statuses():
            return {key: status for _, key, _, status, _ in showcase.checks(self.inspect())}
        self.assertEqual(set(statuses().values()), {"Verified"})
        (self.project / "shield").write_text("changed")
        self.assertEqual(statuses()["showcase.shield.states"], "Needs verification")
        self.assertEqual(statuses()["showcase.health.states"], "Verified")
        self.quality["current"]["sha256"] = "b" * 64
        self.assertEqual(statuses()["showcase.package"], "Needs verification")
        self.rules.clear()
        self.assertNotEqual(statuses()["showcase.health.parity"], "Verified")

    def test_dashboard(self):
        self.components[1]["entry"] = "javascript:<script>bad()</script>"
        self.inspect()
        dashboard.generate(self.root)
        page = (self.root / "design-system.html").read_text()
        self.assertIn('href="http://localhost:5173/components/shield"', page)
        self.assertNotIn('href="javascript:', page)
        self.assertIn("&lt;script&gt;", page)
        main = (self.root / "dashboard.html").read_text()
        self.assertIn("design-system.html#showcase", main)
        self.assertIn("showcase.shield.states", main)
        self.assertIn("showcase.package", main)
