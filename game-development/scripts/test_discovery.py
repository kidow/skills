import json
from pathlib import Path
import re
import tempfile
import unittest

import dashboard
import discovery
import game
import game_checks
import genre_priority


def example(name):
    doc = (game.AUDIT.parent / (name + ".md")).read_text()
    return json.loads(re.search(r"\x60{3}json\n(.*?)\n\x60{3}", doc, re.S)[1])


class DiscoveryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "docs/game"
        self.root.mkdir(parents=True)
        (self.root / "progress.md").write_text("- Genre: puzzle\n- Next: Export <room>\n")
        self.path = self.root / "discovery.json"
        self.plan = example("priority-selection")
        self.first = self.plan["risks"][0]
        self.second = self.plan["risks"][1]

    def save(self):
        self.path.write_text(json.dumps(self.plan))
        return discovery.load(self.root)

    def statuses(self):
        self.save()
        return {k:s for g,k,_,s,_ in game_checks.inventory(self.root) if g == discovery.GROUP}

    def html(self):
        dashboard.generate(self.root)
        return (self.root / "dashboard.html").read_text()

    def test_legacy_and_first_view(self):
        self.assertIn("Export &lt;room&gt;", self.html())
        self.first["test"] = "Scout <guard>"
        self.assertEqual(self.statuses(), {"discovery.promise":"Verified", "discovery.risk":"Verified",
                                           "risk.light":"Planned", "priority.order":"Verified"})
        html = self.html()
        self.assertLess(html.index('id="priority"'), html.index('id="roadmap"'))
        self.assertLess(html.index('id="priority"'), html.index('id="checklist"'))
        self.assertIn("Scout &lt;guard&gt;", html)
        self.assertIn("Revisit when two guard", html)
        self.assertNotIn("risk.portraits", html)
        self.assertIn("Current checks · 1 open", html)

    def test_genre_coverage_and_hybrid(self):
        catalog = genre_priority.defaults()
        self.assertEqual(set(catalog), {p.stem for p in (game_checks.REF / "genres").glob("*.md")})
        self.assertTrue(all(len(row) == 4 and all(row) for row in catalog.values()))
        (self.root / "progress.md").write_text("- Genre: Horror + Puzzle / horror")
        self.plan["priority"]["risk"] = "unknown"
        self.assertEqual(self.statuses()["priority.order"], "Missing")
        html = self.html()
        self.assertEqual(html.count("horror · Presentation"), 1)
        self.assertIn("puzzle · Systems", html)
        self.assertIn("Choose one risk", html)

    def test_stage_display_does_not_waive_checks(self):
        self.plan["phase"] = "prototype"
        self.save()
        rows = list(game_checks.inventory(self.root))
        self.assertNotIn("Later", [row[3] for row in rows])
        required = sum(row[3] != "N/A" for row in rows)
        html = self.html()
        self.assertIn("Later 9", html)
        self.assertIn("Later 7", html)
        self.assertIn(f"/ {required - 2 - 7} applicable checks", html)
        design = self.root / "design-system.html"
        self.assertIn("Later · Vertical slice", design.read_text())
        self.assertIn("design.record", [row[1] for row in rows if row[3] == "Missing"])
        self.plan["phase"] = "slice"
        self.save()
        self.assertIn("Later 4", self.html())
        self.assertNotIn("Later · Vertical slice", design.read_text())

    def test_package_and_deviation(self):
        rules = [("art", None, "Missing", "Deviation · fix", "")]
        cards = [({}, "", [("showcase.package", "Test", "Missing", "")])]
        result, pending = genre_priority.schedule(self.plan, {}, rules, cards)
        self.assertEqual(result, rules)
        self.assertEqual(pending[0][2][0][2], "Later")
        quality = {"current": {"sha256": "a" * 64}}
        self.assertEqual(genre_priority.schedule(self.plan, quality, rules, cards)[1], cards)

    def test_rank_and_block(self):
        self.second.update(state="active", test="Test portraits", signal="Correct identity")
        self.plan["risks"].reverse()
        self.assertIn(self.first["test"], discovery.focus(self.root, self.save(), {}))
        self.first.update(state="blocked", reason="Need test device")
        self.assertIn("Test portraits", discovery.focus(self.root, self.save(), {}))
        self.assertEqual(self.statuses()["risk.light"], "Missing")
        self.second.update(state="later")
        self.assertIn("Need test device", discovery.focus(self.root, self.save(), {}))
        self.plan["override"] = dict(action="Fix crash", why="Lost save", signal="Recover")
        self.assertIn("Fix crash", discovery.focus(self.root, self.save(), {}))
        self.assertEqual(self.statuses()["risk.light"], "Missing")

    def test_progressive_checks_and_forecast(self):
        self.first.update(state="resolved", observed="Changed speed", decision="Keep", evidence="session 1")
        self.plan.update(phase="prototype", **example("prototype-experiments"))
        self.assertTrue(all(s == "Verified" for s in self.statuses().values()))
        self.assertNotIn("discovery.slice", self.statuses())
        self.plan.update(phase="slice", **example("vertical-slice"))
        self.assertEqual(self.statuses()["discovery.slice"], "Verified")
        self.assertNotIn("discovery.estimate", self.statuses())
        self.plan.update(phase="production", scale="small", forecast="One room plus QA")
        self.assertEqual(self.statuses()["discovery.estimate"], "Missing")
        self.plan["scale_reason"] = "One room is the complete game"
        self.assertEqual(self.statuses()["discovery.estimate"], "Verified")
        self.plan["scale"] = "repeated"
        self.assertEqual(self.statuses()["discovery.estimate"], "Missing")
        self.plan.update(example("production-readiness"))
        self.assertEqual(self.statuses()["discovery.estimate"], "Verified")
        self.assertIn("6 × 5 h = 30 h", self.html())
        self.plan["units"][1]["name"] = "Orchard"
        self.assertEqual(self.statuses()["discovery.estimate"], "Missing")
        self.assertNotIn("6 × 5 h", self.html())

    def test_missing_evidence_and_feedback(self):
        self.plan.update(phase="prototype", **example("prototype-experiments"))
        self.plan.pop("feedback")
        self.first.update(state="resolved", observed="Seen", decision="Keep", evidence="file:run.txt")
        self.assertEqual(self.statuses()["discovery.prototype"], "Missing")
        self.assertEqual(self.statuses()["risk.light"], "Needs verification")
        self.assertIn("Recheck", discovery.focus(self.root, self.save(), {}))
        path = self.root.parent.parent / "run.txt"
        path.write_text("Verified in room")
        self.assertEqual(self.statuses()["risk.light"], "Verified")

    def test_invalid_record(self):
        self.second["id"] = "light"
        with self.assertRaises(ValueError):
            self.save()
        self.assertIn("Check discovery.json", self.html())
        self.second["id"] = "other"
        self.plan["units"] = [{"hours":True}]
        with self.assertRaises(ValueError):
            self.save()
        self.path.unlink()
        self.path.symlink_to(self.root / "progress.md")
        with self.assertRaises(ValueError):
            discovery.load(self.root)

    def test_negative_outcome_is_a_review_but_cannot_advance(self):
        self.plan.update(phase="slice", **example("prototype-experiments"))
        self.plan.update(verdict="iterate", decision="Move the patrol before the fork")
        results = self.statuses()
        self.assertEqual(results["discovery.prototype"], "Verified")
        self.assertEqual(results["discovery.direction"], "Missing")
        self.assertIn("Revise", discovery.focus(self.root, self.save(), {}))
        self.plan.update(verdict="stop")
        self.assertIn("Hold expansion", discovery.focus(self.root, self.save(), {}))
