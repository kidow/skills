import hashlib
import os
from unittest.mock import patch
import json
from pathlib import Path
import tempfile
import unittest

import asset_library
import dashboard
import game
import game_checks
import shader_lab


class ShaderTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name)
        self.root = self.base / "docs/game"
        self.root.mkdir(parents=True)
        (self.root / "progress.md").write_text("- Version: demo")
        for file in ("a.png", "b.png", "noise.png", "water.frag"):
            (self.base / file).write_text(file)
        self.source = self.base / "water.frag"
        self.source.write_text("// </pre><script>danger()</script>")
        self.shader = dict.fromkeys(shader_lab.FIELDS, "Recorded test result")
        self.shader.update(mode="runtime", authoring="original", dependencies=["noise.png"],
                           before="a.png", after="b.png", passed=True,
                           webgl_review=hashlib.sha256(self.source.read_bytes()).hexdigest())
        self.production = dict(scope="standard", techniques=["noise"], purpose="Locate landing",
                               parameters="Density 1–3 tested", overlap="Four ponds tested", delivery="clear")
        self.shader["production"] = self.production
        self.entry = dict(name="Pond", source="water.frag", category="Shaders", shader=self.shader)
        self.path = self.root / "asset-library.json"

    def load(self):
        self.path.write_text(json.dumps([self.entry]))
        return next(asset_library.load(self.root))

    def verify(self, snapshot):
        items = {"water.frag": dict(status="Verified", snapshot=snapshot)}
        (self.root / "review.json").write_text(json.dumps(dict(items=items)))
        return items

    def test_preserve_only_verified_unchanged_legacy_on_sync(self):
        del self.shader["production"]
        self.assertEqual(self.load()[2], "Missing")
        groups = {"Shaders": dict(sources=["water.frag"], references=["a.png"])}
        cwd = os.getcwd()
        self.addCleanup(os.chdir, cwd)
        os.chdir(self.base)
        with patch.object(game, "ROOT", Path("docs/game")):
            snap = game.review_snapshot(groups)["water.frag"]
            self.assertTrue(snap["shader"]["production_required"])
            self.verify(snap)
            self.assertEqual(self.load()[2], "Missing")
            del snap["shader"]["production_required"]
            prior = self.verify(snap)
            self.assertEqual(self.load()[2], "Verified")
            self.assertEqual(game.reconcile(game.review_snapshot(groups, prior), prior), prior)
            (self.base / "noise.png").write_text("different input")
            self.assertEqual(self.load()[2], "Missing")
            self.assertTrue(game.review_snapshot(groups, prior)["water.frag"]["shader"]["production_required"])

    def test_layers_and_checklist(self):
        for scope in ("representative", "complex", "issue"):
            self.production["scope"] = scope
            self.assertEqual(self.load()[2], "Missing")
        check = next(r for r in game_checks.inventory(self.root) if r[0] == "Shader Lab")
        self.assertIn("Intermediate stages", check[2])
        self.assertIn("intermediate layer", check[4])
        layer = dict(name="Mask <script>", capture="mask.png")
        self.production["layers"] = [layer]
        file = self.base / "mask.png"
        file.write_bytes((self.base / "a.png").read_bytes())
        self.assertEqual(self.load()[2], "Missing")
        file.write_text("mask")
        entry, _, status = self.load()
        self.assertEqual(status, "Needs verification")
        self.verify(dict(shader=entry["shader_snapshot"]))
        self.assertEqual(self.load()[2], "Verified")
        dashboard.generate(self.root)
        html = (self.root/"shader-lab.html").read_text()
        self.assertIn("Mask &lt;script&gt;", html)
        self.assertIn("thebookofshaders.com/11/", html)
        file.write_text("new mask")
        self.assertEqual(self.load()[2], "Needs verification")
        for bad in ("../image.png", "https://example.org/a.png", "water.frag", None):
            layer["capture"] = bad
            self.assertEqual(self.load()[2], "Missing")

    def test_compare_when_uncertain(self):
        self.production["delivery"] = "compare"
        self.assertEqual(self.load()[2], "Missing")
        self.assertIn("Runtime vs baked", self.load()[0]["shader_review"])
        variant = dict(response="Immediate", quality="No seams", gpu_ms=0, memory_mib=2)
        pair = self.production["comparison"] = dict(scene="Pier at 720p", runtime=dict(variant, capture="b.png"),
                                                   baked=dict(variant, capture="b.png"))
        self.assertEqual(self.load()[2], "Missing")
        (self.base / "loop.mp4").write_text("loop")
        pair["baked"]["capture"] = "loop.mp4"
        self.assertEqual(self.load()[2], "Needs verification")
        dashboard.generate(self.root)
        html = (self.root/"shader-lab.html").read_text()
        self.assertIn("Runtime · Selected", html)
        self.assertIn("GPU 0 ms", html)
        for bad in (False, -1, float("nan"), float("inf"), "0"):
            pair["runtime"]["gpu_ms"] = bad
            self.assertEqual(self.load()[2], "Missing")
        pair["runtime"]["gpu_ms"] = 1
        self.production["impact"] = "Alters safe area"
        self.assertEqual(self.load()[2], "Missing")
        self.production["approval"] = "Owner decision 12"
        self.assertEqual(self.load()[2], "Needs verification")

    def test_optional_uniform_limits(self):
        default = shader_lab.DEFAULT
        preset = dict(default, density=16, distortion=0.5)
        self.assertTrue(shader_lab.presets_ok({"Custom":preset}))
        self.assertFalse(shader_lab.presets_ok({"Custom":preset, "Old":default}))
        for change in (dict(density=17), dict(distortion=-1), dict(density=True)):
            self.shader["presets"] = {"Custom":dict(preset, **change)}
            self.assertNotIn("fragment", self.load()[0])

    def test_drift(self):
        entry, _, _ = self.load()
        snap = {"shader":entry["shader_snapshot"]}
        items = {"water.frag":dict(status="Verified", snapshot=snap)}
        (self.root / "review.json").write_text(json.dumps(dict(items=items)))
        self.assertEqual(self.load()[2], "Verified")
        (self.base / "noise.png").write_text("changed")
        self.assertEqual(self.load()[2], "Needs verification")
        self.source.write_text("replacement")
        entry, _, state = self.load()
        self.assertEqual(state, "Missing")
        self.assertNotIn("fragment", entry)
        self.assertEqual(next(r[3] for r in game_checks.inventory(self.root) if r[0]=="Shader Lab"), "Missing")

    def test_pages(self):
        self.shader["algorithm"] = "waves"
        self.assertEqual(self.load()[2], "Missing")
        (self.root / "algorithms.json").write_text('{"systems":[{"id":"waves"}]}')
        self.assertEqual(self.load()[2], "Needs verification")
        dashboard.generate(self.root)
        for page in ("dashboard", "asset-library", "algorithms"):
            self.assertIn("shader-lab.html", (self.root/(page+".html")).read_text())
        html = (self.root/"shader-lab.html").read_text()
        self.assertIn("algorithms.html#alg.waves", html)
        self.assertIn("&lt;script&gt;", html)
        self.assertNotIn("<script>danger()", html)
        self.assertIn('class="lab"', html)

    def test_external_even_cc0_needs_approval(self):
        self.shader["authoring"] = "external"
        self.entry["provenance"] = dict(
            provider="Example", author="Studio", url="https://example.org/shader",
            license="CC0-1.0", commercial=True, original="water.frag", notice="notice.txt",
            checked="2026-01-01", credit="Studio", changes="Ported", style="Approved",
            used_in="Harbor", modification=True, modified=True, redistribution=True,
            public_repository=True, attribution=False)
        (self.base/"notice.txt").write_text("Fixture notice")
        self.assertNotIn("fragment", self.load()[0])
        self.entry["provenance"]["approval"] = "Owner decision 2"
        self.assertIn("fragment", self.load()[0])
        self.entry["provenance"]["commercial"] = False
        self.assertNotIn("fragment", self.load()[0])

    def test_no_unreviewed_execution(self):
        self.shader["authoring"] = "external"
        self.assertNotIn("fragment", self.load()[0])
        self.shader["authoring"] = "original"
        del self.shader["webgl_review"]
        self.assertNotIn("fragment", self.load()[0])
        self.shader["passed"] = False
        self.assertEqual(self.load()[2], "Missing")
