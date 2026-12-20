import json
import tempfile
import unittest
from pathlib import Path

import dashboard
import design_system as ds
import game_checks


def verified_system(root):
    (root / "showcase.json").write_text(json.dumps(dict(mode="excluded", reason="Single static sprite")))
    path = root / "design-system.json"
    rule = dict(id="target", area="art", kind="sample", reference="Ring", current="Ring",
                use="Arena", observed="Ring visible", result="match", evidence="a.png")
    data = dict(phase="approved", approval="Scene choice 2", rules=[rule],
                excluded={a: "Static single sprite demo" for a in ds.AREAS if a != "art"})
    path.write_text(json.dumps(data))
    rule["reviewed"] = next(row[-1] for row in ds.inspect(root) if row[1])
    path.write_text(json.dumps(data))


class DesignTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name) / "docs/game"
        self.root.mkdir(parents=True)
        self.path = self.root / "design-system.json"
        self.rules = [
            dict(id=name, area="foundations", kind="color", reference="#112233",
                 current="#112233", use="HUD", observed="Checked shield at 720p",
                 result="match", evidence=name + ".txt")
            for name in ("shield", "health")]
        self.data = dict(phase="approved", approval="UI review 4", rules=self.rules)
        for rule in self.rules:
            (Path(temp.name) / rule["evidence"]).write_text("runtime capture log")

    def audit(self, stale=False):
        self.path.write_text(json.dumps(self.data))
        return [r for r in ds.inspect(self.root, stale) if r[1]]

    def test_scope(self):
        for rule, row in zip(self.rules, self.audit()):
            rule["reviewed"] = row[-1]
        self.assertEqual([r[2] for r in self.audit()], ["Verified"] * 2)
        (self.root.parent.parent / "shield.txt").write_text("changed")
        self.assertEqual([r[2] for r in self.audit()], ["Needs verification", "Verified"])
        self.assertEqual(self.audit(True)[1][2], "Needs verification")
        self.data["phase"] = "temporary"
        self.assertEqual(self.audit()[1][2], "In progress")

    def test_exception(self):
        rule = self.rules[0]
        rule.update(current="#556677", result="different", reason="High contrast mode")
        self.assertEqual(self.audit()[0][2], "Missing")
        rule["exception"] = "Owner approval 5"
        rule["reviewed"] = self.audit()[0][-1]
        self.assertEqual(self.audit()[0][2], "Verified")
        rule["current"] = "#889900"
        self.assertEqual(self.audit()[0][2], "Needs verification")

    def test_page_and_checklist(self):
        self.data["excluded"] = {"audio": "Silent game"}
        self.rules[0].update(use="<script>bad()</script>", evidence="../outside")
        self.assertFalse(self.audit()[0][-1])
        (self.root / "progress.md").write_text("# Progress")
        dashboard.generate(self.root)
        html = (self.root / "design-system.html").read_text()
        self.assertIn("Silent game", html)
        self.assertIn("&lt;script&gt;", html)
        self.assertIn("design-system.html", (self.root / "dashboard.html").read_text())
        rows = {r[1]: r[3] for r in game_checks.inventory(self.root)}
        self.assertEqual(rows["design.audio"], "N/A")
        self.assertEqual(rows["design.foundations.shield"], "Needs verification")

    def test_invalid_records(self):
        for raw in ("{", "null", '{"phase":"approved","rules":[{}]}'):
            self.path.write_text(raw)
            self.assertEqual(ds.inspect(self.root)[0][2], "Missing")
        self.rules[0].update(kind="button", states=["<script>"])
        self.assertFalse(self.audit())
