import json
from pathlib import Path
import re
import tempfile
import unittest

import algorithms
import dashboard
import game_checks


class CaptureTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name)
        self.root = self.project / "docs/game"
        self.root.mkdir(parents=True)
        (self.root / "progress.md").write_text("- Version: v1\n")
        self.item = dict(id="route", rule="Avoid water", comparison="Engine versus BFS",
                         decision="Engine meets needs", budget="2 ms", observation="No crossing",
                         export="run.json")
        self.data = dict(origin="game", build="v1", id="route", cases=[
            dict(input="Start <north>", result="Exit", performance="1 ms", passed=True,
                 grid=[["S", 80]], legend="Traffic"),
            dict(input="Wall", result="Stopped", performance="1 ms", boundary=True, passed=True,
                 bars={"Time": 1}, scale=2, legend="ms")])

    def inspect(self):
        (self.root / "algorithms.json").write_text(json.dumps(dict(systems=[self.item])))
        (self.project / "run.json").write_text(json.dumps(self.data))
        return next(algorithms.inspect(self.root))

    def test_review(self):
        first = self.inspect()
        self.assertEqual(first[2], "Needs verification")
        self.item["reviewed"] = re.search(r"<code>([a-f0-9]{64})", first[-1])[1]
        self.assertEqual(self.inspect()[2], "Verified")
        self.assertEqual(next(algorithms.inspect(self.root, True))[2], "Needs verification")
        dashboard.generate(self.root)
        html = (self.root / "algorithms.html").read_text()
        for label in ("Capture A", "Capture B", "<meter", "<table", "&lt;north&gt;"):
            self.assertIn(label, html)
        self.assertIn("algorithms.html", (self.root / "dashboard.html").read_text())
        self.data["cases"][0]["result"] = "Detour"
        self.assertEqual(self.inspect()[2], "Needs verification")
        self.data["cases"][1]["passed"] = False
        self.assertEqual(self.inspect()[2], "Missing")
        self.assertIn("Missing", [r[3] for r in game_checks.inventory(self.root) if r[1] == "alg.route"])

    def test_scope_requires_reason(self):
        path = self.root / "algorithms.json"
        def scope(items, reason):
            path.write_text(json.dumps(dict(systems=items, excluded=reason)))
            return next(r for r in game_checks.inventory(self.root) if r[1] == "alg.scope")
        for reason in ("", "TBD", "N/A"):
            self.assertEqual(scope([], reason)[3], "Missing")
        reason = "Fixed input drill with no variable outcomes or costly simulation"
        self.assertEqual(scope([], reason)[3:], ("N/A", reason))
        dashboard.generate(self.root)
        self.assertIn(reason, (self.root / "algorithms.html").read_text())
        self.assertEqual(scope([self.item], reason)[3], "Missing")

    def test_rejection(self):
        self.data["origin"] = "example"
        self.assertEqual(self.inspect()[2], "Missing")
        self.data["origin"] = "game"
        self.data["build"] = "v0"
        self.assertEqual(self.inspect()[2], "Needs verification")
        self.item["export"] = "../run.json"
        self.assertEqual(self.inspect()[2], "Missing")
