import json
from pathlib import Path
import tempfile
import unittest

import accessibility
import dashboard
import game_checks


class AccessTests(unittest.TestCase):
    def setUp(self):
        project = tempfile.TemporaryDirectory()
        self.addCleanup(project.cleanup)
        self.root = Path(project.name) / "docs/game"
        self.root.mkdir(parents=True)
        (self.root/"progress.md").write_text("- Version: rc1")
        self.path = self.root/"accessibility.json"
        self.item = dict(implemented=True, passed=True, build="rc1", device="PC", input="Controller",
                         task="Navigate to settings", observed="Focus restored", evidence="file:proof.txt",
                         claim="Gamepad menu navigation", limitations="Menus only", player_test="Pending")
        self.checks = {"navigation": self.item}
        self.proof = Path(project.name)/"proof.txt"
        self.proof.write_text("Test capture")

    def save(self):
        self.path.write_text(json.dumps(dict(checks=self.checks)))
        return {r[1]: r[3] for r in game_checks.inventory(self.root) if r[1].startswith("access.")}

    def page(self):
        return accessibility.render(self.root, False, "", game_checks.badge)

    def test_catalog_and_scope(self):
        self.assertEqual(len(accessibility.CATALOG), 28)
        self.checks.update(vr=dict(excluded="Flat screen only"), fov=dict(excluded="TBD"),
                           reminder=dict(area="Cognitive", level="Intermediate", label="Return to quest"))
        rows = self.save()
        self.assertEqual(rows["access.vr"], "N/A")
        self.assertEqual(rows["access.fov"], "Missing")
        self.assertEqual(rows["access.reminder"], "Missing")
        self.assertEqual(rows["access.navigation"], "Verified")
        dashboard.generate(self.root)
        self.assertIn("accessibility.html", (self.root/"dashboard.html").read_text())
        self.assertIn("Return to quest", (self.root/"accessibility.html").read_text())
        with self.assertRaises(ValueError):
            game_checks.require(self.root)

    def test_disclosures(self):
        self.item["feedback"] = "<script>unsafe</script>"
        self.save()
        self.assertIn("Gamepad menu navigation", self.page())
        self.assertNotIn("<script>unsafe", self.page())
        self.assertNotIn(self.item["claim"], accessibility.render(self.root, True, "", game_checks.badge))
        self.proof.unlink()
        self.assertNotIn(self.item["claim"], self.page())
        self.proof.write_text("New report")
        self.item["build"] = "previous"
        self.assertEqual(self.save()["access.navigation"], "Needs verification")
        self.assertNotIn(self.item["claim"], self.page())
        self.item["passed"] = False
        self.assertEqual(self.save()["access.navigation"], "Missing")
        self.item["excluded"] = "Previously failed"
        self.assertEqual(self.save()["access.navigation"], "Missing")

    def test_blockers_and_decisions(self):
        item = dict(self.item, area="Speech", level="Advanced", label="Silent confirmation",
                    blocker="Extraction requires spoken confirmation", decisions={"fairness":None, "cost":None})
        self.checks["extract"] = item
        self.assertEqual(self.save()["access.extract"], "Missing")
        self.assertEqual(next(accessibility.inspect(self.root))[2], "extract")
        self.assertIn("Await owner decision on fairness", self.page())
        self.assertNotIn("Await owner decision on cost", self.page())
        item["decisions"]["fairness"] = "Review 2 approved equal range"
        self.save()
        self.assertIn("Await owner decision on cost", self.page())
        item["decisions"]["cost"] = "Review 3 approved local option"
        self.assertEqual(self.save()["access.extract"], "Verified")
        self.checks["extract"] = dict(area="Speech", level="Advanced", label="Silent confirmation",
                                      blocker=item["blocker"], excluded="Too difficult")
        self.assertEqual(self.save()["access.extract"], "Missing")
        self.item["blocker"] = "Gamepad navigation previously blocked"
        self.assertEqual(self.save()["access.navigation"], "Verified")

    def test_invalid(self):
        for raw in ('{"checks":null}', '{"checks":{"bad":{}}}', '{"checks":{},"checks":{}}'):
            self.path.write_text(raw)
            self.assertEqual(next(accessibility.rows(self.root, False))[3], "Missing")
