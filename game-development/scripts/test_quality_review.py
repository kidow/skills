import json
import tempfile
import unittest
from pathlib import Path

import dashboard
import game_checks
import quality_review as quality


def sample():
    data = dict(current=dict(build="v2", launch="open game", controls="E", result="ready", passed=True),
                previous=dict(build="v1", launch="open backup", result="replayed", passed=True),
                start="gate <west>", divergence="tick 30")
    for name in quality.ROUTES:
        data[name] = dict(build="v2", input=name, expected="event", observed="event", passed=True,
                          origin="Scripted gameplay", media=["a.png", "b.png"])
    return data


def answers():
    return "".join(f"- quality.{k} | Verified | recorded run\n"
                   if k not in ("diagnosis", "views", "swap", "costs")
                   else f"- quality.{k} | N/A | text-only first build without generated assets or defects\n"
                   for k in quality.CHECKS)


class QualityTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.root = self.base / "docs/game"
        self.root.mkdir(parents=True)
        for name in ("a.png", "b.png"):
            (self.base / name).write_bytes(b"fixture")
        self.data = sample()
        (self.root / "progress.md").write_text("- Genre: action")
        (self.root / "checklist.md").write_text(answers())

    def statuses(self):
        (self.root / "quality.json").write_text(json.dumps(self.data))
        return {k: s for group,k,_,s,_ in game_checks.inventory(self.root) if group == "Playable quality"}

    def test_paths_and_dashboard(self):
        self.assertEqual(list(self.statuses().values()).count("Verified"), 5)
        dashboard.generate(self.root)
        html = (self.root / "dashboard.html").read_text()
        for anchor in ("quality-review", "playable-builds", "playtest-evidence", "generation-costs"):
            self.assertIn(f'href="#{anchor}"', html)
            self.assertIn(f'id="{anchor}"', html)
        self.assertIn("gate &lt;west&gt;", html)
        self.data["alternate"]["build"] = "v1"
        self.assertEqual(self.statuses()["quality.routes"], "Needs verification")
        self.data["alternate"]["build"] = "v2"
        self.data["alternate"]["origin"] = "Offline render"
        self.assertEqual(self.statuses()["quality.capture"], "Needs verification")
        self.data["alternate"]["media"] = ["../private.png"]
        with self.assertRaises(ValueError):
            self.statuses()

    def test_failed_recovery_and_missing_capture(self):
        self.data["previous"]["passed"] = False
        self.data["recovery"]["passed"] = False
        (self.base / "a.png").unlink()
        rows = self.statuses()
        for key in ("capture", "routes", "recovery"):
            self.assertEqual(rows["quality." + key], "Needs verification")

    def test_costs(self):
        paid = dict(kind="paid", model="sample", count=1, accepted=0, rejected=1,
                    id="one", state="reserved", currency="USD", amount="0.12")
        jobs = [paid, dict(paid, id="two", state="confirmed", amount="0.10"),
                dict(paid, id="three", currency="EUR"),
                dict(model="local", kind="local", count=3, accepted=2, rejected=1)]
        self.data["jobs"] = jobs
        self.assertEqual(self.statuses()["quality.costs"], "Missing")
        checklist = self.root / "checklist.md"
        checklist.write_text(answers().replace("quality.costs | N/A", "quality.costs | Verified"))
        self.assertEqual(self.statuses()["quality.costs"], "Needs verification")
        self.assertEqual(list(map(str, quality.costs(jobs)["USD"])), ["0.10", "0.12"])
        paid["state"] = "confirmed"
        self.assertEqual(list(map(str, quality.costs(jobs)["USD"])), ["0.22", "0"])
        jobs[2]["state"] = "confirmed"
        self.assertEqual(self.statuses()["quality.costs"], "Verified")
        with self.assertRaises(ValueError):
            quality.costs(jobs + [paid])
        with self.assertRaises(ValueError):
            quality.costs([dict(paid, amount="-10")])
