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

    def external(self):
        self.entry["provenance"] = self.entry.pop("oga")
        self.data.update(provider="Studio", url="https://example.org/kit", modification=True,
                         modified=True, redistribution=True, public_repository=True, attribution=False)
        self.approve()

    def state(self):
        return next(r[3] for r in game_checks.inventory(self.root) if r[0] == "Studio")

    def test_sketchfab_import(self):
        self.external()
        uid = "a" * 32
        self.data.update(provider="Sketchfab", url="https://sketchfab.com/3d-models/prop-" + uid,
                         uid=uid, acquisition="website", format="GLB", rights_cleared=True,
                         rights_review="Original materials and mesh", engine_passed=True,
                         engine_review="LOD and collision passed", comparison="Matches <village>",
                         effort="Two hours vs six", engine_evidence="run.png")
        self.entry["category"] = "3D Models"
        def state():
            return next(r[3] for r in game_checks.inventory(self.root) if r[0] == "Sketchfab")
        self.approve()
        self.assertEqual(state(), "Missing")
        Path("run.png").write_bytes(b"fixture")
        self.approve()
        self.assertEqual(state(), "Verified")
        (self.root / "progress.md").write_text("# Project")
        dashboard.generate(self.root)
        html = (self.root / "asset-library.html").read_text()
        for phrase in (uid, "Matches &lt;village&gt;", "Engine evidence", "Two hours vs six"):
            self.assertIn(phrase, html)
        Path("run.png").write_bytes(b"replacement")
        self.assertEqual(state(), "Needs verification")
        for key, value in (("uid", "b" * 32), ("url", "https://example.com/3d-models/" + uid),
                           ("rights_cleared", False), ("engine_passed", False),
                           ("license", "CC-BY-NC-4.0"), ("acquisition", "viewer")):
            with self.subTest(key=key):
                old = self.data[key]
                self.data[key] = value
                self.approve()
                self.assertEqual(state(), "Missing")
                self.data[key] = old

    def test_sketchfab_candidate_only(self):
        uid = "c" * 32
        row = dict(name="Inn", reason="Compare roof", uid=uid,
                   url="https://sketchfab.com/3d-models/inn-" + uid)
        (self.root / "asset-candidates.json").write_text(json.dumps([row]))
        (self.root / "progress.md").write_text("# Project")
        dashboard.generate(self.root)
        html = (self.root / "asset-library.html").read_text()
        self.assertIn('data-provider="Sketchfab"', html)
        self.assertFalse(any(r[0] == "Sketchfab" for r in game_checks.inventory(self.root)))
        self.assertFalse((self.root / "THIRD_PARTY_NOTICES.draft.md").exists())

    def test_market_shortlist(self):
        row = dict(name="Tiles", reason="Compare ground", tier="free", contents="Tiles <16>",
                   url="https://www.gamedevmarket.net/asset/tiles", original="old.png")
        (self.root / "asset-candidates.json").write_text(json.dumps([row]))
        (self.root / "progress.md").write_text("# Project")
        dashboard.generate(self.root)
        html = (self.root / "asset-library.html").read_text()
        for label in ('data-provider="GameDev Market"', 'Tiles &lt;16&gt;', 'approval before download'):
            self.assertIn(label, html)
        self.assertNotIn("old.png", html)
        self.assertFalse(any(r[0] == "GameDev Market" for r in game_checks.inventory(self.root)))
        self.assertFalse((self.root / "THIRD_PARTY_NOTICES.draft.md").exists())

    def test_market_import(self):
        self.external()
        Path("build.txt").write_text("Checked web release")
        self.data.update(url="https://gamedevmarket.net/asset/ui-pack", tier="free",
                         license="GameDev Market Pro Licence", obligations="Embedded use only",
                         alternative="No fitting CC0 pack", approval="Decision 4",
                         restore="Licensed account", private_check="Checked index and restore",
                         role="supporting", format="PNG", contents="Nine buttons", gaps="Missing hover",
                         effort="One hour vs three", rights_review="Embedded UI, no marks",
                         rights_cleared=True, export_passed=True, export_review="Reviewed packaged UI",
                         export_evidence="build.txt", redistribution=False, public_repository=False)

        def status():
            return next(r[3] for r in game_checks.inventory(self.root) if r[0] == "GameDev Market")

        self.approve()
        self.assertEqual(status(), "Verified")
        Path("build.txt").write_text("Changed build")
        self.assertEqual(status(), "Needs verification")
        for key, value in dict(license="CC0-1.0", approval="", redistribution=True,
                               public_repository=True, role="signature", tier="paid",
                               export_passed=False, export_evidence="missing.txt").items():
            old = self.data[key]
            self.data[key] = value
            self.approve()
            self.assertEqual(status(), "Missing", key)
            self.data[key] = old
        self.data.update(role="signature", identity_approval="Exception 8", tier="paid",
                         purchase_approval="Budget 2")
        self.approve()
        self.assertEqual(status(), "Verified")

    def test_icon_family(self):
        import design_system
        self.external()
        rule = dict(id="icons.combat", area="components", kind="sample", reference="Solid",
                    current="Solid", use="Combat", evidence="proof.png", credit_approval="Approval 7",
                    result="match", observed="Recognizable at 16px")
        Path("proof.png").write_bytes(b"screen")
        design = self.root / "design-system.json"
        record = dict(phase="approved", approval="UI review", rules=[rule])
        design.write_text(json.dumps(record))
        rule["reviewed"] = next(r[4] for r in design_system.inspect(self.root) if r[1])
        design.write_text(json.dumps(record))
        Path("locked.png").write_bytes(b"locked")
        Path("shield.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg"><title>Shield test</title></svg>')
        self.data["original"] = "shield.svg"
        self.entry.update(category="Icons", icon=dict(id="block", rule="icons.combat", purpose="Skill",
                          used_in="HUD", observed="Clear at 16px", states={"locked": "locked.png"}))
        url = "https://game-icons.net/1x1/lorc/shield.html"
        credit = "Shield by Artist " + url + " https://creativecommons.org/licenses/by/3.0/ recolored"
        self.data.update(url=url, license="CC-BY-3.0", approval="Approval 7", attribution=True,
                         obligations="Credit", credit=credit, credits="credits.txt", credit_check="Menu")
        def status():
            return next(r[3] for r in game_checks.inventory(self.root) if r[0] == "Game-icons.net")
        self.approve()
        self.assertEqual(status(), "Missing")
        Path("credits.txt").write_text(credit)
        self.approve()
        self.assertEqual(status(), "Verified")
        (self.root / "progress.md").write_text("# Project")
        dashboard.generate(self.root)
        self.assertIn("Shared icons", (self.root / "design-system.html").read_text())
        html = (self.root / "asset-library.html").read_text()
        self.assertNotIn("<title>Shield test</title>", html)
        for label in ('data-purpose="Skill"', 'data-provider="Game-icons.net"', "64px", "locked.png", 'src="../../shield.svg"'):
            self.assertIn(label, html)
        Path("locked.png").write_bytes(b"changed")
        self.assertEqual(status(), "Needs verification")
        self.data["approval"] = "Different family"
        self.approve()
        self.assertEqual(status(), "Needs verification")

    def test_private_and_modified(self):
        self.external()
        self.assertEqual(self.state(), "Verified")
        self.data.update(license="CC-BY-4.0", obligations="Credit", approval="Decision 3")
        self.approve()
        self.assertEqual(self.state(), "Missing")
        self.data.update(license="CC0-1.0")
        self.data.update(redistribution=False, public_repository=False)
        self.approve()
        self.assertEqual(self.state(), "Missing")
        self.data.update(approval="Decision 3", alternative="No matching pack",
                         restore="Restore from licensed account", private_check="Checked index")
        self.approve()
        self.assertEqual(self.state(), "Verified")
        self.data["modification"] = False
        self.approve()
        self.assertEqual(self.state(), "Missing")

    def test_required_credit(self):
        self.external()
        self.data.update(license="CC-BY-4.0", approval="Decision 2", obligations="Attribution",
                         attribution=True, credit="Artist BY", credits="credits.txt", credit_check="Menu 3")
        self.approve()
        self.assertEqual(self.state(), "Missing")
        Path("credits.txt").write_text("Music\nArtist BY")
        self.approve()
        self.assertEqual(self.state(), "Verified")
        Path("credits.txt").write_text("Art\nArtist BY")
        self.assertEqual(self.state(), "Needs verification")

    def test_draft(self):
        self.external()
        (self.root / "progress.md").write_text("- Genre: action")
        (self.root / "asset-candidates.json").write_text(json.dumps([
            dict(name="Alternate slider", url=self.url, reason="Scale")]))
        path = self.root / "THIRD_PARTY_NOTICES.draft.md"
        dashboard.generate(self.root)
        self.assertIn("Studio", path.read_text())
        self.assertNotIn("Alternate slider", path.read_text())
        self.data["credit"] = "Updated line"
        self.save()
        dashboard.generate(self.root)
        self.assertIn("Updated line", path.read_text())
        path.write_text(path.read_text() + "Manual addition")
        dashboard.generate(self.root)
        self.assertTrue(path.read_text().endswith("Manual addition"))
        self.assertIn("Preserved edited draft", (self.root / "asset-library.html").read_text())
