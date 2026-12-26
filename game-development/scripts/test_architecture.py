"""Synthetic integration fixtures for the offline architecture review."""
import json
from pathlib import Path
import tempfile
import unittest

import architecture
import architecture_page
import dashboard
import game_checks


def fixture(root):
    base = root.parent.parent
    (base/"drill.py").write_text("def score(n): return n+1")
    (base/"test_drill.py").write_text("from drill import score\nassert score(0)==1")
    flow = {k:["drill", action] for k,action in zip(architecture.FLOW, (
        "Tap a target", "Reject misses", "Increment score", "Show score", "Clear run on retry"))}
    return dict(flow=flow, systems=[dict(id="drill", responsibility="Resolve taps", owns=["run.score"],
                sources=["drill.py"], tests=["test_drill.py"], passed=True, observed="One hit, one point, retry resets")])


def verify(root, data):
    path = root/"architecture.json"
    path.write_text(json.dumps(data))
    report = architecture.inspect(root)
    for item in data["systems"]:
        row = report.systems[item["id"]]
        if not row.stamp:
            raise AssertionError(row.note)
        item["reviewed"] = row.stamp
    path.write_text(json.dumps(data))


def verified_architecture(root):
    verify(root, fixture(root))


class Architecture(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.root = self.base/"docs/game"
        self.root.mkdir(parents=True)
        (self.root/"progress.md").write_text("- Version: v1")
        self.data = fixture(self.root)
        self.main = self.data["systems"][0]
        self.path = self.root/"architecture.json"

    def inspect(self):
        self.path.write_text(json.dumps(self.data))
        return architecture.inspect(self.root)

    def display(self):
        (self.base/"hud.js").write_text("export const hud = String")
        (self.base/"hud.log").write_text("one label after restart")
        hud = dict(id="hud", responsibility="Display score", owns=[], depends=["drill"],
                   sources=["hud.js"], tests=["hud.log"], passed=True, observed="Shows zero on retry")
        self.data["systems"].append(hud)
        self.data["flow"]["feedback"][0] = "hud"
        return hud

    def test_minimum_and_drift(self):
        self.assertTrue(architecture.inspect(self.root).error)
        self.display()
        verify(self.root,self.data)
        self.assertEqual([c[3] for c in self.inspect().checks()],["Verified","Verified"])
        self.assertTrue(all(c[3]=="Needs verification" for c in architecture.inspect(self.root,True).checks()))
        (self.base/"hud.js").write_text("changed")
        self.assertEqual([c[3] for c in self.inspect().checks()],["Verified","Needs verification"])
        verify(self.root,self.data)
        (self.base/"test_drill.py").write_text("additional case")
        self.assertEqual([c[3] for c in self.inspect().checks()],["Needs verification","Verified"])
        self.main["owns"].append("run.combo")
        self.assertEqual([c[3] for c in self.inspect().checks()],["Needs verification","Needs verification"])

    def test_graph_and_flow(self):
        hud = self.display()
        hud["owns"] = ["Run.Score"]
        self.assertTrue(all("Conflicting" in c[4] for c in self.inspect().checks()))
        hud["owns"] = []
        self.main["depends"] = ["hud"]
        self.assertTrue(all("Circular" in c[4] for c in self.inspect().checks()))
        self.main["depends"] = ["unregistered"]
        self.assertIn("dependency",self.inspect().systems["drill"].note)
        self.data["flow"].pop("change")
        self.assertTrue(self.inspect().error)

    def test_transitions_events_and_decisions(self):
        self.display()
        self.main.update(machine=dict(initial="active", edges=[["active","timeout","done"]],
                         denied="Tap rejected after timeout"),
                         events=[dict(name="hit",delivery="queued",to=["hud"],cleanup="Drain on retry",
                                      duplicate="Track hit ID",overflow="Combine HUD updates")])
        verify(self.root,self.data)
        self.main["machine"]["edges"].append(["lost","reset","active"])
        self.assertIn("Unreachable",self.inspect().systems["drill"].note)
        self.main["machine"]["edges"].pop()
        self.main["events"][0]["to"] = ["hud","hud"]
        self.assertIn("subscribers",self.inspect().systems["drill"].note)
        self.main["events"][0]["to"] = ["hud"]
        self.main["decisions"] = {"saves":None}
        self.assertIn("Owner decision",self.inspect().systems["drill"].note)
        self.main["decisions"]["saves"] = "Owner review 4"
        self.main["events"][0]["delivery"] = "immediate"
        self.assertEqual(self.inspect().systems["hud"].status,"Needs verification")

    def test_optimization(self):
        self.main.update(patterns=[dict(id="object-pool",why="Measured allocation spikes",
                          alternative="Direct allocation exceeded budget")],
                         pool=dict(reset="Cleared all callbacks",overflow="Recycle cosmetic bursts only"))
        self.assertIn("Measure",self.inspect().systems["drill"].note)
        measure = dict(metric="p95",unit="ms",before=23,after=17,target=16,goal="max",scenario="Same burst")
        self.main["measurements"] = [measure]
        self.assertIn("target missed",self.inspect().systems["drill"].note)
        measure["after"] = 12
        verify(self.root,self.data)
        self.main["patterns"][0]["id"] = "unsupported"
        self.assertIn("Unknown",self.inspect().systems["drill"].note)

    def test_event_usage_and_unrelated_groups(self):
        hud = self.display()
        self.main["patterns"] = [dict(id="observer",why="Score notification",alternative="Direct call")]
        self.assertIn("publisher",self.inspect().systems["drill"].note)
        self.main["events"] = [dict(name="score",to=["hud"],delivery="immediate",
                                   cleanup="Disconnect on exit",duplicate="One call per hit")]
        verify(self.root,self.data)
        self.data["systems"].extend([dict(hud,id="unrelated",depends=["extra"]),dict(hud,id="extra",depends=[])])
        self.assertIn("Connect",self.inspect().systems["extra"].note)

    def test_preserve_manual_page(self):
        target = self.root/"architecture.html"
        target.write_text("hand edited")
        with self.assertRaisesRegex(ValueError,"Preserved"):
            dashboard.generate(self.root)
        self.assertEqual(target.read_text(),"hand edited")

    def test_navigation_and_safety(self):
        self.display()
        self.main["responsibility"] = "<script>unsafe()</script>"
        self.main.update(assets=["hit.png"],algorithms=["aim"],multiplayer=True)
        self.assertIn("Asset Library",self.inspect().systems["drill"].note)
        (self.base/"hit.png").write_bytes(b"art")
        (self.root/"asset-library.json").write_text('[{"name":"Hit","category":"VFX","source":"hit.png"}]')
        (self.root/"algorithms.json").write_text('{"systems":[{"id":"aim"}]}')
        (self.root/"multiplayer.json").write_text('{"play":"local"}')
        verify(self.root,self.data)
        dashboard.generate(self.root)
        html = (self.root/"architecture.html").read_text()
        for s in ("algorithms.html#alg.aim","asset-library.html#asset-","multiplayer.html#checks",
                  "&lt;script&gt;",'href="../../drill.py"', "2 of 2 verified"):
            self.assertIn(s,html)
        self.assertNotIn("<script>unsafe",html)
        self.assertIn("architecture.html",(self.root/"dashboard.html").read_text())
        self.main["sources"] = ["../escape"]
        self.assertIn("unsafe",self.inspect().systems["drill"].note)
        self.main["sources"] = ["alias.py"]
        (self.base/"alias.py").symlink_to(self.base/"drill.py")
        self.assertIn("unsafe",self.inspect().systems["drill"].note)
        self.path.write_text("{")
        error = architecture.inspect(self.root)
        self.assertIn("Missing",architecture_page.render(error,"",game_checks.badge))

    def test_catalog(self):
        base = Path(architecture.__file__).resolve().parents[1]/"references/engineering/patterns"
        self.assertEqual(len(architecture.CATALOG),19)
        for slug, group in architecture.CATALOG.items():
            self.assertTrue((base/group/(slug+".md")).is_file(),slug)
