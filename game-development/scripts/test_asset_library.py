import json
import struct
import tempfile
import unittest
import zlib
from pathlib import Path

import asset_library
import dashboard
import game_checks


def sample(project):
    root = project / "docs/game"
    root.mkdir(parents=True)
    (root / "progress.md").write_text("- Project: Library test\n- Genre: puzzle\n")

    def chunk(kind, data):
        return (struct.pack(">I", len(data)) + kind + data +
                struct.pack(">I", zlib.crc32(kind + data)))

    sheet = (b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">2I5B", 2, 1, 8, 2, 0, 0, 0))
             + chunk(b"IDAT", zlib.compress(b"\0\xff\0\0\0\xff\0")) + chunk(b"IEND", b""))
    (project / "mob #1.png").write_bytes(sheet)
    (project / "coin.obj").write_text("v 0 0 0\nv 1 0 0\nv 0 1 1\nf -3 -2 -1\n")
    clips = [dict(name="Idle", start=0, width=1, height=1, count=2, fps=4),
             dict(name="Attack", start=1, width=1, height=1, count=1, fps=4)]
    entries = [dict(name="Slime <test>", category="Monsters", source="mob #1.png", clips=clips),
               dict(name="Spark", category="VFX", source="spark.gif", planned=True),
               dict(name="Old", category="Items", source="deleted.png")]
    (root / "asset-library.json").write_text(json.dumps(entries))
    items = {"mob #1.png": dict(status="Verified", snapshot=dict(family="Monsters")),
             "coin.obj": dict(status="Pending", snapshot=dict(family="3D Models"))}
    (root / "review.json").write_text(json.dumps(dict(items=items)))
    dashboard.generate(root)
    return root


class AssetTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name)
        self.root = sample(self.project)

    def test_page(self):
        html = (self.root / "asset-library.html").read_text()
        self.assertIn("3 assets · 1 missing", (self.root / "dashboard.html").read_text())
        self.assertIn("Slime &lt;test&gt;", html)
        self.assertIn("mob%20%231.png", html)
        self.assertIn("data-mesh=", html)
        self.assertIn("data-clips=", html)
        self.assertNotIn("deleted.png", html)
        self.assertEqual(html.count("<section "), 3)
        self.assertFalse(any(s == "Verified" for _, _, s in asset_library.load(self.root, stale=True)))

    def test_only_designated_plans(self):
        def tasks():
            return [(r[2], r[3]) for r in game_checks.inventory(self.root) if r[0] == "Asset Library"]
        self.assertEqual(tasks(), [("Spark", "Missing")])
        (self.project / "spark.gif").write_bytes(b"placeholder")
        self.assertEqual(tasks(), [("Spark", "Needs verification")])

    def test_safe_files(self):
        with self.assertRaises(ValueError):
            asset_library.local(self.root, "../outside")
        path = self.root / "asset-library.html"
        path.write_text("existing page")
        with self.assertRaises(ValueError):
            dashboard.generate(self.root)
        self.assertEqual(path.read_text(), "existing page")

    def test_sound_comparisons(self):
        for name in ("door.wav", "heavy.wav", "latch.wav"):
            (self.project / name).write_bytes(b"fixture")
        cue = dict(trigger="Close <gate>", behavior="Only on contact",
                   variants={"Heavy": "heavy.wav"}, layers={"Latch": "latch.wav"})
        record = dict(name="Door", source="door.wav", category="Audio", sfx=cue)
        html = asset_library.card(self.root, record, {}, "Needs verification", dashboard.preview)
        self.assertIn("Close &lt;gate&gt;", html)
        self.assertIn("Only on contact", html)
        self.assertEqual(html.count("<audio "), 3)
        self.assertIn("Compare variations (1)", html)
        self.assertIn("Listen to individual layers (1)", html)
        cue["layers"]["Latch"] = "missing.wav"
        self.assertIn("Audio unavailable", asset_library.sound_panel(self.root, cue, dashboard.preview))
        cue["layers"]["Latch"] = "../outside.wav"
        with self.assertRaises(ValueError):
            asset_library.sound_panel(self.root, cue, dashboard.preview)

    def test_bad_geometry(self):
        obj = self.project / "coin.obj"
        obj.write_text("v nan 0 1\nf 1 2 3\n")
        self.assertIsNone(asset_library.mesh(obj))
