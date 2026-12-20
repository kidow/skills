import json
import os
from pathlib import Path
import tempfile
import unittest

import asset_library
import dashboard
import game
import game_checks


class Imports(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(tmp.name)
        self.root = game.ROOT
        self.root.mkdir(parents=True)
        self.url = "https://opengameart.org/content/ui-pack"
        self.data = dict(url=self.url, author="Artist", license="CC0-1.0", commercial=True,
                         original="old.png", notice="notice.txt", checked="2026-01-01",
                         credit="Artist CC0", changes="Recolored", style="Matches UI", used_in="Menu")
        self.entry = dict(name="Slider", category="UI", source="new.png", oga=self.data, planned=True)
        for name in ("old.png", "notice.txt", "new.png", "credits.txt"):
            Path(name).write_text(name)
        self.groups = {"UI": dict(references=["old.png"], sources=["new.png"])}

    def save(self):
        (self.root / "asset-library.json").write_text(json.dumps([self.entry]))

    def approve(self):
        self.save()
        snapshot = game.review_snapshot(self.groups)
        self.items = {"new.png": dict(snapshot=snapshot["new.png"], status="Verified")}
        (self.root / "review.json").write_text(json.dumps(dict(items=self.items)))

    def statuses(self):
        return [row[3] for row in game_checks.inventory(self.root)
                if row[0] in ("OpenGameArt", "Asset Library")]

    def test_shortlist(self):
        path = self.root / "asset-candidates.json"
        row = dict(name="<test>", reason="Compare contrast", url=self.url)
        path.write_text(json.dumps([row]))
        link, page = asset_library.render(self.root, {}, False, "", dashboard.preview)
        self.assertIn("0 assets", link)
        self.assertIn("&lt;test&gt;", page)
        self.assertIn('data-origin="Shortlist"', page)
        self.assertEqual(self.statuses(), [])
        path.write_text(json.dumps([dict(row, url="javascript:alert(1)")]))
        with self.assertRaises(ValueError):
            asset_library.render(self.root, {}, False, "", dashboard.preview)

    def test_adoption_and_drift(self):
        self.approve()
        self.assertEqual(self.statuses(), ["Verified"])
        page = asset_library.render(self.root, self.items, False, "", dashboard.preview)[1]
        for part in ("old.png", "new.png", self.url, "Commercial use · Cleared"):
            self.assertIn(part, page)
        for name in ("old.png", "new.png", "notice.txt"):
            Path(name).write_text("changed")
            self.assertEqual(self.statuses(), ["Needs verification"])
            Path(name).write_text(name)
        self.data["style"] = "New baseline"
        self.save()
        self.assertEqual(self.statuses(), ["Needs verification"])
        Path("new.png").unlink()
        self.assertEqual(self.statuses(), ["Missing"])

    def test_attribution(self):
        self.data["license"] = "CC-BY-4.0"
        self.approve()
        self.assertEqual(self.statuses(), ["Missing"])
        self.data.update(approval="Owner decision 4", obligations="Credit and mark edits", credits="credits.txt")
        self.approve()
        self.assertEqual(self.statuses(), ["Verified"])
        Path("credits.txt").unlink()
        self.assertEqual(self.statuses(), ["Missing"])
        self.data.update(license="CC0-1.0", commercial=False)
        self.approve()
        self.assertEqual(self.statuses(), ["Missing"])
