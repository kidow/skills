import json
from pathlib import Path
import tempfile
import unittest

from dashboard import generate
from player_support import panels


class SupportTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name).resolve()
        self.root = self.project / "docs/game"
        self.root.mkdir(parents=True)
        self.source = self.root / "player-support.json"
        self.page = self.root / "dashboard.html"
        sample = Path(__file__).resolve().parents[1] / "references/templates/player-support.example.json"
        self.data = json.loads(sample.read_text(encoding="utf8"))
        (self.root / "progress.md").write_text("- Version: demo-1")

    def save(self):
        self.source.write_text(json.dumps(self.data))
        generate(self.root)
        return self.page.read_text(encoding="utf8")

    def test_optional_and_escaped(self):
        nav, cards = panels(self.root, {})
        self.assertIn('href="#player-guide"', nav)
        self.assertIn("No guide content recorded yet", cards)
        self.assertNotIn('id="controls"', cards)
        self.data["controls"][0]["profile"] = "PrivateMapping"
        self.data["controls"][0]["action"] = "<script>alert(1)</script>"
        html = self.save()
        for key in self.data.keys() - {"build"}:
            self.assertIn(f'id="{key}"', html)
            self.assertIn(f'href="#{key}"', html)
        self.assertNotIn("<script>", html)
        self.assertNotIn("PrivateMapping", html)
        self.assertIn("&lt;script&gt;", html)
        self.assertEqual(html.count("<svg "), 3)

    def test_binding_source_refresh_and_failure(self):
        bindings = self.project / "actions.json"
        rows = self.data.pop("controls")
        self.data["bindings"] = "actions.json"
        bindings.write_text(json.dumps(rows))
        self.assertIn("<kbd>Space</kbd>", self.save())
        rows[0]["default"] = "Shift + F"
        bindings.write_text(json.dumps(rows))
        latest = self.save()
        self.assertIn("<kbd>Shift + F</kbd>", latest)
        self.assertNotIn("<kbd>Space</kbd>", latest)
        for bad in ("../actions.json", str(bindings), "actions.txt"):
            self.data["bindings"] = bad
            with self.assertRaises(ValueError):
                self.save()
            self.assertEqual(self.page.read_text(encoding="utf8"), latest)

    def test_status_evidence(self):
        row = self.data["compatibility"][0]
        row["status"] = "Verified"
        with self.assertRaises(ValueError):
            self.save()
        row["evidence"] = "Device 1"
        self.assertIn("<td>Verified</td>", self.save())
        self.data["build"] = "old"
        html = self.save()
        self.assertIn("Build mismatch", html)
        self.assertNotIn("<td>Verified</td>", html)
        self.assertIn("<td>Unknown</td>", html)

    def test_controls_populate_internal_preview(self):
        self.data.pop("player-guide")
        html = self.save()
        self.assertIn('id="controls"', html)
        self.assertIn('id="player-guide"', html)
        self.assertIn('href="#player-guide"', html)
        self.assertIn("Internal preview", html)
        self.assertIn("<td>Space</td>", html)

    def test_layout_variants(self):
        rows = self.data["controls"]
        rows[0].update(device="Keyboard AZERTY", default="Z")
        rows[1].update(device="Switch", default="B")
        rows[2].update(device="Steam Deck", default="A")
        html = self.save()
        self.assertEqual(html.count("<svg "), 3)
        for key in ("Z", "B", "A"):
            self.assertIn(f"<title>{key} Jump</title>", html)

    def test_link_and_shape(self):
        self.data = {"build": "demo-1", "controls": [{}]}
        with self.assertRaises(ValueError):
            self.save()
        self.source.unlink()
        self.source.symlink_to(self.root / "progress.md")
        with self.assertRaises(ValueError):
            panels(self.root, {})
