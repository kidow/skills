import base64
import json
from pathlib import Path
import tempfile
import unittest

import dashboard
import game_checks
import ui_review


class ScreenTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.root = self.base / "docs/game"
        self.root.mkdir(parents=True)
        (self.root / "progress.md").write_text("# Project")
        self.path = self.root / "ui-review.json"
        png = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII=")
        for name in ("menu.png", "hud.png"):
            (self.base / name).write_bytes(png)
        self.ref = dict(game="Test <game>", platform="PC keyboard", state="Open",
                        observed="Focus visible", decision="Keep focus cue", date="2026-01-01",
                        timestamp="00:12", url="https://example.org/watch?v=demo")
        self.items = [dict(id=k, capture=k+".png", references=[self.ref], passed=True,
                           **{field:"Example observation" for field in ui_review.FIELDS}) for k in ("menu","hud")]

    def rows(self):
        self.path.write_text(json.dumps(dict(screens=self.items)))
        return list(ui_review.collect(self.root))

    def test_pages_and_targeted_review(self):
        for item, row in zip(self.items, self.rows()):
            item["reviewed"] = row[4]["stamp"]
        self.assertEqual([r[2] for r in self.rows()], ["Verified"]*2)
        dashboard.generate(self.root)
        for name in ui_review.TITLES:
            self.assertIn(name+".html", (self.root/"dashboard.html").read_text())
        refs = (self.root/"ui-references.html").read_text()
        self.assertIn("Test &lt;game&gt;", refs)
        self.assertNotIn("data:image", refs)
        self.assertIn("ui-inspector.html#menu", refs)
        self.assertIn("data:image/png", (self.root/"ui-inspector.html").read_text())
        with (self.base/"hud.png").open("ab") as file:
            file.write(b"change")
        self.assertEqual([r[3] for r in game_checks.inventory(self.root) if r[0]=="UI Inspector"],
                         ["Verified","Needs verification"])

    def test_permission_and_paths(self):
        self.ref["preview"] = "menu.png"
        self.assertEqual(self.rows()[0][2], "Missing")
        dashboard.generate(self.root)
        self.assertNotIn("data:image", (self.root/"ui-references.html").read_text())
        self.ref["permission"] = "Owner-created test fixture"
        self.assertEqual(self.rows()[0][2], "Needs verification")
        self.ref["preview"] = "../escape.png"
        self.assertEqual(self.rows()[0][2], "Missing")
        self.ref["url"] = "javascript:alert(1)"
        self.assertEqual(self.rows()[0][2], "Missing")

    def test_scope(self):
        self.assertEqual(next(ui_review.collect(self.root))[2], "Missing")
        self.path.write_text('{"excluded":"Headless gameplay simulation"}')
        self.assertEqual(next(ui_review.collect(self.root))[2], "N/A")
