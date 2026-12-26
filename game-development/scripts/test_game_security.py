import json
from pathlib import Path
import tempfile
import unittest

import dashboard
import game_checks
import game_security as security


def verified_security(root):
    data = dict(engine="other", basis="Local single-player exercise", features=[], checks={})
    path = root / "security.json"
    path.write_text(json.dumps(data))
    for _, key, _, _, _ in security.inspect(root)[2]:
        data["checks"][key.split(".")[1]] = dict(tool="manual", result="pass",
                                                observed="Checked synthetic build", inputs=["a.png"])
    path.write_text(json.dumps(data))
    for key, stamp in security.inspect(root)[3].items():
        data["checks"][key]["stamp"] = stamp
    path.write_text(json.dumps(data))
    return data


class SecurityTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.root = self.base / "docs/game"
        self.root.mkdir(parents=True)
        (self.base / "a.png").write_text("fixture")
        (self.root / "progress.md").write_text("- Version: demo")

    def save(self, data, name="security"):
        (self.root / (name + ".json")).write_text(json.dumps(data))

    def statuses(self):
        return {k:s for _, k, _, s, _ in security.inspect(self.root)[2]}

    def test_scope(self):
        self.assertEqual(self.statuses(), {"security.scope":"Missing"})
        self.save(dict(engine="godot", basis="Party game", features=["ugc"]))
        self.save(dict(targets=["Android", "Web"], online=True, public=True), "delivery")
        self.save(dict(play="online", voice="party", steam=True, modes=["pvp"]), "multiplayer")
        self.assertEqual(security.inspect(self.root)[0], 4)
        for key in ("web", "android", "steam", "competitive", "multiplayer", "social", "service", "ugc"):
            self.assertEqual(self.statuses()["security." + key], "Missing")
        self.assertEqual(self.statuses()["security.package"], "Later")

    def test_input_and_candidate(self):
        data = verified_security(self.root)
        self.assertEqual(set(self.statuses().values()), {"Verified"})
        (self.base / "script.gd").write_text("first")
        data["checks"]["files"]["inputs"] = ["script.gd"]
        self.save(data)
        self.assertEqual(self.statuses()["security.files"], "Needs verification")
        self.assertEqual(self.statuses()["security.engine"], "Verified")
        data["checks"]["files"]["stamp"] = security.inspect(self.root)[3]["files"]
        self.save(data)
        (self.base / "script.gd").write_text("second")
        self.assertEqual(self.statuses()["security.files"], "Needs verification")
        self.save(dict(current=dict(build="v2", sha256="a"*64)), "quality")
        self.assertEqual(set(self.statuses().values()), {"Needs verification"})
        verified_security(self.root)
        self.save(dict(current=dict(build="v2", sha256="b"*64)), "quality")
        self.assertEqual(set(self.statuses().values()), {"Needs verification"})

    def test_risk(self):
        data = verified_security(self.root)
        row = data["checks"]["secrets"]
        for result in ("blocked", "low", "unknown"):
            row["result"] = result
            self.save(data)
            self.assertEqual(self.statuses()["security.secrets"], "Missing")
        row.update(result="low", reason="Local fixture only", plan="Remove before next milestone")
        self.save(data)
        self.assertEqual(self.statuses()["security.secrets"], "Verified")
        row["inputs"] = ["../private.txt"]
        self.save(data)
        self.assertEqual(self.statuses()["security.secrets"], "Missing")

    def test_scan_must_finish_before_review(self):
        data = verified_security(self.root)
        row = data["checks"]["secrets"]
        row.update(tool="gitleaks", version="fixture")
        for state in (None, "pending", "failed", "incomplete", "missing", "unknown"):
            row["scan"] = state
            self.save(data)
            self.assertNotEqual(self.statuses()["security.secrets"], "Verified")
        row["scan"] = "completed"
        self.save(data)
        self.assertEqual(self.statuses()["security.secrets"], "Verified")
        row["result"] = "blocked"
        self.save(data)
        self.assertEqual(self.statuses()["security.secrets"], "Missing")

    def test_dashboard(self):
        data = verified_security(self.root)
        data["checks"]["engine"].update(observed="private sample", result="blocked")
        self.save(data)
        dashboard.generate(self.root)
        page = (self.root / "security.html").read_text()
        self.assertIn('id="security.engine"', page)
        self.assertNotIn("private sample", page)
        self.assertIn("security.html#security.engine", (self.root / "dashboard.html").read_text())
        self.assertIn("security.engine", [k for _,k,_,s,_ in game_checks.inventory(self.root) if s=="Missing"])
        self.save(dict(engine="unity", features=["unknown"], basis="Example"))
        self.assertEqual(self.statuses(), {"security.scope":"Missing"})
