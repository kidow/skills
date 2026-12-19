import json
from pathlib import Path
import tempfile
import unittest

import dashboard
import game_checks
import title_screen


class TitleTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.root = self.base / "docs/game"
        self.root.mkdir(parents=True)
        (self.root / "progress.md").write_text("- Genre: action")
        self.path = self.root / "title-screen.json"
        self.answers = {"title." + k: ("Verified", "test run") for k in
                        {**title_screen.COMMON, **title_screen.SPECIFIC}}
        self.answers["title.concept"] = ("Verified", "Owner approved B - design meeting")
        self.answers["title.live"] = ("Verified", "Owner approved build - build 6")
        self.data = dict(selected="B", concepts={k:k+".png" for k in "ABCD"},
                         capture={"Run":"play.mp4"}, background={"Scene":"B.png"},
                         audio={"Theme":"entry.wav"}, motion={"Loop":"play.mp4"})
        for name in ("A.png","B.png","C.png","D.png","play.mp4","entry.wav"):
            (self.base / name).write_bytes(b"fixture")

    def statuses(self):
        self.path.write_text(json.dumps(self.data))
        return {key: status for _,key,_,status,_ in
                title_screen.rows(self.root, self.answers, game_checks.evaluate)}

    def test_approvals_and_proof(self):
        self.assertEqual(set(self.statuses().values()), {"Verified"})
        self.data["selected"] = "C"
        self.assertEqual(self.statuses()["title.live"], "Needs verification")
        self.data["selected"] = "B"
        (self.base / "D.png").unlink()
        self.assertEqual(self.statuses()["title.concept"], "Needs verification")
        (self.base / "entry.wav").unlink()
        self.assertEqual(self.statuses()["title.audio"], "Needs verification")

    def test_direct_requires_reason_and_retains_entry_tests(self):
        self.data = {"mode":"direct"}
        for reason in ("TBD", "Owner approved direct - ", "No title"):
            self.answers["title"] = ("N/A", reason)
            self.assertEqual(self.statuses()["title.live"], "Missing")
        self.answers["title"] = ("N/A", "Owner approved direct - Instant play")
        self.answers["title.boot"] = ("N/A", "No menu")
        status = self.statuses()
        self.assertEqual(status["title.boot"], "Missing")
        self.assertEqual(status["title.return"], "Verified")
        self.assertEqual(list(status.values()).count("N/A"), 7)

    def test_dashboard_and_paths(self):
        self.data["audio"] = {"<Music>":"entry.wav"}
        self.statuses()
        dashboard.generate(self.root)
        html = (self.root / "dashboard.html").read_text()
        for label in ('href="#title-screen"', "Selected concept · B", "&lt;Music&gt;",
                      "<audio ", "<video ", "../../A.png"):
            self.assertIn(label, html)
        self.data["capture"] = {"Run":"../outside.mp4"}
        with self.assertRaises(ValueError):
            self.statuses()
