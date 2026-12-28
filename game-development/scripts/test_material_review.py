import json
import os
from pathlib import Path
import unittest

import asset_library
import dashboard
import game
import game_checks
import shader_lab
import test_maps
from test_design_system import verified_system


class MaterialReview(unittest.TestCase):
    def setUp(self):
        self.maps = test_maps.Maps()
        self.maps.setUp()
        self.addCleanup(self.maps.doCleanups)
        self.root, self.base = self.maps.root, self.maps.base
        for name in ("a.png", "swatch.png", "scene.png", "oak.json", "normal.png", "rough.png",
                     "disp.png", "wet.png", "rain.frag", "second.json"):
            (self.base / name).write_text(name)
        verified_system(self.root)
        self.material = dict(family="target", method="Matsynth", mode="baked", width_m=1.25,
                             choice="Stable grain in the distance", rights="Reviewed original inputs",
                             mapping="UV follows beam", style="match", observed="Visible at dusk",
                             budget="4 MiB on target", revision="Pinned reference", recipe="Oak seed 4",
                             sample="swatch.png", scene="scene.png", passed=True,
                             channels=dict(base="tiles.png", normal="normal.png",
                                           roughness="rough.png", height="disp.png"))
        self.material["import"] = "Color and data checked"
        self.entry = dict(name="Oak <board>", source="oak.json", category="Materials", material=self.material)
        self.items = [self.entry]
        self.save()

    def save(self):
        (self.root / "asset-library.json").write_text(json.dumps(self.items))

    def load(self):
        self.save()
        return list(asset_library.load(self.root))

    def verify(self):
        self.save()
        cwd = os.getcwd()
        try:
            os.chdir(self.base)
            snap = game.review_snapshot({"Surfaces":dict(sources=[i["source"] for i in self.items],
                                                          references=["a.png"])})
        finally:
            os.chdir(cwd)
        items = {k:dict(status="Verified", snapshot=v) for k,v in snap.items()}
        (self.root / "review.json").write_text(json.dumps(dict(items=items)))

    def test_changed_channel_is_local(self):
        other = dict(self.material, channels=dict(self.material["channels"], roughness="a.png"))
        self.items.append(dict(self.entry, name="Pine", source="second.json", material=other))
        self.verify()
        self.assertEqual([r[2] for r in self.load()], ["Verified", "Verified"])
        (self.base / "rough.png").write_text("revised")
        self.assertEqual([r[2] for r in self.load()], ["Needs verification", "Verified"])
        (self.base / "rough.png").unlink()
        self.assertEqual([r[2] for r in self.load()], ["Missing", "Verified"])
        rows = [r for r in game_checks.inventory(self.root) if r[0] == "Materials"]
        self.assertEqual([r[3] for r in rows], ["Missing", "Verified"])

    def test_baseline_and_exception(self):
        self.material["style"] = "different"
        self.assertEqual(self.load()[0][2], "Missing")
        self.material.update(approval="Art review 3", reason="Wet doorway variant")
        self.verify()
        self.assertEqual(self.load()[0][2], "Verified")
        (self.base / "a.png").write_text("new baseline")
        self.assertEqual(self.load()[0][2], "Needs verification")
        self.material["family"] = "unknown"
        self.assertEqual(self.load()[0][2], "Missing")

    def test_missing_and_invalid(self):
        for changes in (dict(channels=[]), dict(width_m=True), dict(scene="swatch.png"),
                        dict(inputs={"seed":"../outside"}), dict(sample="https://invalid.example/x.jpg"),
                        dict(revision=""), dict(mode="runtime"), dict(critical=True), dict(passed=False)):
            with self.subTest(changes=changes):
                self.entry["material"] = dict(self.material, **changes)
                self.assertEqual(self.load()[0][2], "Missing")
        self.entry["material"] = dict(self.material, method="authored", channels={"base":"tiles.png"},
                                      omitted="Painted color only, constant roughness")
        self.assertEqual(self.load()[0][2], "Needs verification")

    def test_pages(self):
        self.maps.item["assets"] = ["oak.json"]
        self.maps.inspect()
        self.material.update(mode="runtime", shader="rain.frag", critical=True, algorithm="route",
                             states={"Dry":"scene.png", "Wet <test>":"wet.png"}, fallback="Static stain")
        self.assertEqual(self.load()[0][2], "Missing")
        shader = dict.fromkeys(shader_lab.FIELDS, "Recorded test result")
        shader.update(mode="runtime", authoring="original", before="scene.png", after="wet.png")
        self.items.append(dict(name="Rain", category="Shaders", source="rain.frag", shader=shader))
        self.verify()
        self.assertEqual(self.load()[0][2], "Verified")
        dashboard.generate(self.root)
        for page, label in (("asset-library", "PBR channels"), ("design-system", "Material families"),
                            ("shader-lab", "Wet &lt;test&gt;"), ("maps", "1.25 m"), ("algorithms", "Matsynth")):
            html = (self.root / (page + ".html")).read_text()
            self.assertIn(label, html)
            self.assertIn("Oak &lt;board&gt;", html)
            self.assertNotIn("Wet <test>", html)
        self.material["states"]["Wet <test>"] = "scene.png"
        self.assertEqual(self.load()[0][2], "Missing")
        self.material["algorithm"] = "absent"
        self.assertIn("critical algorithm", self.load()[0][0]["surface"]["note"])

    def test_no_materials(self):
        self.items.clear()
        self.save()
        row = dict(status="Verified", snapshot=dict(family="Materials"))
        (self.root / "review.json").write_text(json.dumps(dict(items={"tiles.png":row})))
        self.assertNotIn("surface", self.load()[0][0])
        self.assertFalse(any(r[0] == "Materials" for r in game_checks.inventory(self.root)))
