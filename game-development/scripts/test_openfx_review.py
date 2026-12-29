import json
from pathlib import Path
import tempfile
import unittest

import asset_library
import dashboard
import game_checks
import test_asset_library
import test_design_system
import ui_review


class OpenFXTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name)
        self.root = test_asset_library.sample(self.project)
        self.png = (self.project / "mob #1.png").read_bytes()
        for name in ("a.png", "preview.png", "panel.png", "sheet.png", "capture.png"):
            (self.project / name).write_bytes(self.png)
        test_design_system.verified_system(self.root)
        ref = dict(game="Example", platform="PC", state="Open", observed="Visible",
                   decision="Keep", date="2026-01-01", timestamp="0:12", url="https://example.org")
        self.screen = dict(id="menu", capture="capture.png", passed=True, references=[ref],
                           **{k: "Actual observation" for k in ui_review.FIELDS})
        self.write("ui-review.json", dict(screens=[self.screen]))
        self.screen["reviewed"] = next(ui_review.collect(self.root))[4]["stamp"]
        self.write("ui-review.json", dict(screens=[self.screen]))
        self.layer = dict(name="Button", file="panel.png", x=0, y=0, w=2, h=1)
        self.layers = dict(name="menu", settings=dict(seed=1), width=2, height=1,
                           layout=dict(buttons=[dict(x=0,y=0,w=1,h=1)]),
                           frames=[dict(duration=100, layers=[self.layer])])
        self.atlas = dict(name="slash", settings=dict(seed=2), image="sheet.png",
                          pivot=dict(x=0,y=0), loop=False,
                          frames=[dict(filename="sheet.png",x=x,y=0,w=1,h=1,duration=1000/24)
                                  for x in (1,0)])
        spec = dict(revision="Test revision", style="Approved ramp", rights="Fixture rights",
                    approval="Fixture owner", approved=True, cleared=True, passed=True,
                    engine_test="Fixture run", rule="target")
        self.menu = dict(spec, manifest="layers.json", screen="menu", native_ui=True,
                         localization="Two languages at game scale", interaction="Keyboard and pointer")
        self.effect = dict(spec, manifest="atlas.json", attachment="Sword hand", timing="Frame 2")
        self.entries = [dict(name="Main <menu>", category="UI", source="preview.png", openfx=self.menu),
                        dict(name="Slash",category="VFX",source="sheet.png",openfx=self.effect)]
        self.save()
        self.items = {e["source"]:dict(status="Verified", snapshot=dict(openfx=e["fx_snapshot"]))
                      for e, _, _ in asset_library.load(self.root, {})}
        self.write("review.json", dict(items=self.items))

    def write(self, name, data):
        (self.root / name).write_text(json.dumps(data))

    def save(self):
        self.write("asset-library.json", self.entries)
        for f, data in [("layers.json", self.layers), ("atlas.json", self.atlas)]:
            (self.project/f).write_text(json.dumps(data))

    def statuses(self):
        self.save()
        return [row[3] for row in game_checks.inventory(self.root) if row[0]=="OpenFX"]

    def test_pages(self):
        self.assertEqual(self.statuses(), ["Verified", "Verified"])
        dashboard.generate(self.root)
        for name in ("asset-library", "design-system", "ui-inspector", "dashboard"):
            page = (self.root / (name+".html")).read_text()
            self.assertIn("OpenFX", page)
            self.assertIn("Main &lt;menu&gt;", page)
            if name == "ui-inspector":
                self.assertIn("OpenFX export bounds", page)
                self.assertIn('href="#menu"', page)
                self.assertNotIn("Slash", page)
        clip = list(asset_library.load(self.root))[1][0]["clips"][0]
        self.assertFalse(clip["loop"])
        self.assertEqual(clip["coords"], [[1,0],[0,0]])
        self.assertAlmostEqual(clip["durations"][0], 1000/24)

    def test_layer_change_and_path(self):
        (self.project/"panel.png").write_bytes(self.png+b"changed")
        self.assertEqual(self.statuses(), ["Needs verification", "Verified"])
        self.layer["file"] = "../outside.png"
        self.assertEqual(self.statuses(), ["Missing", "Verified"])

    def test_independent_checks(self):
        for key in ("native_ui", "approved", "cleared", "passed"):
            self.menu[key] = False
            self.assertEqual(self.statuses(), ["Missing", "Verified"])
            self.menu[key] = True
        self.screen["passed"] = False
        self.write("ui-review.json",dict(screens=[self.screen]))
        self.assertEqual(self.statuses(), ["Missing", "Verified"])
        self.atlas["frames"][0]["x"] = 3
        self.assertEqual(self.statuses(), ["Missing", "Missing"])

    def test_manifest_and_rule(self):
        self.atlas["settings"]["seed"] = 3
        self.assertEqual(self.statuses(), ["Verified", "Needs verification"])
        self.effect["rule"] = "unknown"
        self.assertEqual(self.statuses(), ["Verified", "Missing"])
        (self.project/"preview.png").unlink()
        self.assertEqual(self.statuses(), ["Missing", "Missing"])
