"""Exercise the offline review contract using synthetic fixtures."""
import json
from pathlib import Path
import tempfile
import unittest

import dashboard
import game_checks
import highlights


def selection():
    scene = dict(id="dash", system="Dodge", scenario="Dash through a closing gate",
                 reproduce="Run arena seed 4", reason="Narrow escape reads without sound")
    return dict(candidates=[scene], decision="Show dodge timing over score growth", cuts=[])


class HighlightTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name)
        self.root = self.project / "docs/game"
        self.root.mkdir(parents=True)
        self.path = self.root / "highlights.json"
        self.data = selection()
        self.movie = self.project / "intro.mp4"
        self.movie.write_bytes(b"fixture")
        self.cut = dict(scene="dash", primary=True, channel="Shorts", format="vertical",
                        duration="12 seconds", storyboard="Escape then title", claim="Dash <now>",
                        build="v1", capture="live", video="intro.mp4", rights="Cleared",
                        review="Muted and audible comparison at 6s")
        self.build("v1")

    def build(self, name):
        (self.root / "progress.md").write_text("- Version: " + name)
        (self.root / "quality.json").write_text(json.dumps(dict(current=dict(build=name))))
        (self.root / "delivery.json").write_text(json.dumps(dict(
            public=True, targets=["PC"], online=False, ai=False, content="export", balance="play")))

    def states(self, public=True, stale=False):
        self.path.write_text(json.dumps(self.data))
        return [r[2] for r in highlights.inspect(self.root, stale, dict(public=public))[0]]

    def test_scope(self):
        self.assertEqual(self.states(False), ["Verified", "N/A"])
        self.assertEqual(self.states(), ["Verified", "Missing"])
        self.data["candidates"] *= 2
        self.assertEqual(self.states()[0], "Missing")

    def test_recheck(self):
        self.data["cuts"].append(self.cut)
        self.assertEqual(self.states()[1], "Needs verification")
        token = highlights.signature(self.root, self.cut)
        self.cut.update(approved_token=token, approval="Owner decision 7")
        self.assertEqual(self.states()[1], "Verified")
        self.assertEqual(self.states(stale=True)[1], "Needs verification")
        self.build("v2")
        self.assertEqual(self.states()[1], "Needs verification")
        self.cut.update(compared_token=token, compared_build="v2", comparison="Same gate timing",
                        unchanged=True)
        self.assertEqual(self.states()[1], "Verified")
        self.cut["claim"] += "!"
        self.assertEqual(self.states()[1], "Needs verification")
        self.cut["claim"] = self.cut["claim"][:-1]
        self.movie.write_bytes(b"updated")
        self.assertEqual(self.states()[1], "Needs verification")
        self.movie.unlink()
        self.assertEqual(self.states()[1], "Missing")

    def test_page(self):
        self.data["cuts"] = [self.cut]
        self.states()
        dashboard.generate(self.root)
        main = (self.root / "dashboard.html").read_text()
        self.assertIn('href="highlights.html"', main)
        self.assertIn("highlights.intro", main)
        page = self.root / "highlights.html"
        self.assertIn("Dash &lt;now&gt;", page.read_text())
        self.assertIn("<video controls", page.read_text())
        self.cut["video"] = "../intro.mp4"
        self.assertEqual(self.states()[1], "Missing")
        self.path.write_text("{")
        self.assertIn("highlights.records", game_checks.panel(self.root))
        page.write_text("handwritten")
        with self.assertRaises(ValueError):
            dashboard.generate(self.root)
        self.assertEqual(page.read_text(), "handwritten")
