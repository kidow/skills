import hashlib
import json
from pathlib import Path
import tempfile
import unittest

import asset_library
import dashboard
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
        self.entry = dict(name="Pond", source="water.frag", category="Shaders", shader=self.shader)
        self.path = self.root / "asset-library.json"

    def load(self):
        self.path.write_text(json.dumps([self.entry]))
        return next(asset_library.load(self.root))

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
