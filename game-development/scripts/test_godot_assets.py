import json
import os
import tempfile
import unittest
from pathlib import Path

import asset_library
import dashboard
import game
import game_checks
import godot_demos


class GodotImports(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(temp.name)
        self.root = game.ROOT
        self.root.mkdir(parents=True)
        (self.root / "progress.md").write_text("- Project: Test")
        self.info = dict(kind="runtime", engine="4.6", revision="v2", target="Linux",
                         impact="local", comparison="Cheaper to adapt", inspection="Read the tag",
                         trial="Clean install", export_check="Launch passed", rollback="Removed cleanly",
                         proof="trial.txt", passed=True, code_only=True, notice_only=True,
                         license_file="LICENSE", notice_review="Reviewed the MIT terms")
        self.data = dict(provider="Studio", url="https://example.org/controls", author="Author",
                         license="MIT", commercial=True, notice="terms.txt", original="original.gd",
                         checked="2026-06-01", attribution=False, redistribution=True,
                         modification=True, modified=False, public_repository=True, credit="Author MIT",
                         obligations="Include license", changes="Unchanged", style="No visible UI",
                         used_in="Menu", credits="credits.txt", credit_check="Compared export",
                         godot=self.info)
        self.entry = dict(name="Focus", category="Other", source="focus.gd", provenance=self.data)
        for name in ("focus.gd", "original.gd", "terms.txt", "trial.txt", "LICENSE", "credits.txt"):
            Path(name).write_text("Copyright Author\nExample license text")
        self.library = self.root / "asset-library.json"

    def rows(self):
        self.library.write_text(json.dumps([self.entry]))
        return [r for r in game_checks.inventory(self.root) if r[0] == "Studio"]

    def review(self):
        self.library.write_text(json.dumps([self.entry]))
        snap = game.review_snapshot({"Code": dict(sources=["focus.gd"], references=["terms.txt"])})
        items = {"focus.gd": dict(snapshot=snap["focus.gd"], status="Verified")}
        (self.root / "review.json").write_text(json.dumps(dict(items=items)))
        return self.rows()[0][3]

    def test_demo_catalog_and_lookup(self):
        db = godot_demos.index()
        rows = list(godot_demos.find())
        self.assertEqual(len(rows), 140)
        self.assertEqual(len(list(godot_demos.find(mode="web"))), 93)
        self.assertEqual(len(list(godot_demos.find(mode="local"))), 47)
        self.assertEqual({row["topic"] for row in rows}, set(db["topics"]))
        self.assertEqual(len(db["topics"]), 16)
        directory = godot_demos.INDEX.with_name("godot-demos.md").read_text()
        for row in rows:
            self.assertEqual(directory.count("(" + row["url"] + ")"), 1)
            if row["live"]:
                self.assertEqual(directory.count("(" + row["live"] + ")"), 1)
        self.assertEqual([r["demo"] for r in godot_demos.find("C# pong")],
                         ["mono/multiplayer_pong", "mono/pong"])
        self.assertEqual(list(godot_demos.find("rebind", "input"))[0]["demo"], "gui/input_mapping")

    def test_official_demo_provenance(self):
        row = next(godot_demos.find("gui/input_mapping"))
        self.data.update(url=row["url"], approval="Recorded decision 6")
        self.info.update(demo=row["demo"], revision=row["revision"], kind="system",
                         components="Options script <helper>", rights_review="Reviewed script MIT text",
                         behavior="Rebound jump to F and reopened the game. F jumped.",
                         play_check="Linux export, keyboard. Jump hint changed from Space to <F> after Apply.",
                         edge_case="Two actions requested F. Cancel kept both old slots.")
        self.assertEqual(self.review(), "Verified")
        self.assertEqual(len(self.rows()), 1)
        self.assertIn("gui/input_mapping", self.rows()[0][2])
        dashboard.generate(self.root)
        page = (self.root / "asset-library.html").read_text()
        self.assertIn("Options script &lt;helper&gt;", page)
        self.assertIn(row["live"], page)
        self.assertIn('data-demo="input"', page)
        self.assertIn('data-trial="web"', page)
        self.assertIn('data-play="input"', page)
        self.assertIn('Screen check · Visible response', page)
        self.assertIn('Space to &lt;F&gt;', page)
        self.assertIn("Reference screen check only", self.rows()[0][4])
        self.assertIn("visible feedback", self.rows()[0][2])
        self.assertIn("Escape became a binding", page)
        self.assertIn("Two actions requested F", page)
        self.assertIn(row["trial"]["test"], self.rows()[0][4])
        for field, invalid in (("behavior", ""), ("edge_case", "TBD"),
                               ("play_check", None), ("play_check", "Not tested"),
                               ("play_check", self.info["behavior"]), ("play_check", "Visible response"),
                               ("play_check", row["play"]["result"].upper()),
                               ("behavior", row["play"]["input"]), ("edge_case", row["play"]["apply"]),
                               ("behavior", row["trial"]["result"]), ("edge_case", row["trial"]["test"]),
                               ("edge_case", self.info["behavior"])):
            value = self.info[field]
            self.info[field] = invalid
            self.assertEqual(self.review(), "Missing")
            self.info[field] = value
        self.assertEqual(self.review(), "Verified")
        self.info["play_check"] += " Rechecked on a new keyboard."
        self.assertEqual(self.rows()[0][3], "Needs verification")
        self.assertEqual(self.review(), "Verified")
        self.info["components"] = "Different file"
        self.assertEqual(self.rows()[0][3], "Needs verification")
        for field, value in (("demo", "../bad"), ("demo", "gui/translation"),
                             ("revision", "master"), ("components", ""), ("rights_review", "TBD")):
            old = self.info[field]
            self.info[field] = value
            self.assertEqual(self.review(), "Missing")
            self.info[field] = old
        self.data.pop("godot")
        self.assertEqual(self.review(), "Missing")

    def test_official_demo_shortlist(self):
        row = next(godot_demos.find("networking/multiplayer_bomber"))
        candidate = dict(url=row["url"], name="Bomber", reason="Check joining",
                         godot=dict(demo=row["demo"], kind="system"))
        (self.root / "asset-candidates.json").write_text(json.dumps([candidate]))
        page = asset_library.render(self.root, {}, False, "", dashboard.preview)[1]
        self.assertIn('data-field="demo"', page)
        self.assertIn('data-field="trial"', page)
        self.assertIn('data-field="play"', page)
        self.assertIn('data-play="input"', page)
        self.assertIn("Host 1 and Guest 5", page)
        self.assertIn("loopback only", page)
        self.assertIn('data-trial="interaction"', page)
        self.assertIn("Remote damage unverified", page)
        self.assertIn("No web listing", page)
        self.assertNotIn("Live web demo", page)
        self.assertFalse(any("Official demo" in task for _, _, task, _, _ in game_checks.inventory(self.root)))

    def test_demo_trial_coverage(self):
        trials = godot_demos.trials()
        self.assertEqual(set(trials), set(godot_demos.index()["demos"]))
        for key, trial in trials.items():
            self.assertIn(trial["mode"], godot_demos.MODES)
            self.assertGreaterEqual(trial["frames"], 0)
            for field in ("environment", "action", "result", "adapt", "test", "probe", "scene"):
                self.assertTrue(trial[field].strip(), (key, field))
            for path in [trial["scene"], *trial["scripts"]]:
                self.assertFalse(Path(path).is_absolute() or ".." in Path(path).parts)
        self.assertEqual(sum(bool(r["frames"]) for r in trials.values()), 50)
        self.assertEqual(len(list(godot_demos.find(trial_mode="blocked"))), 9)
        self.assertEqual(next(godot_demos.find("viewport duplicate keyboard"))["demo"],
                         "viewport/split_screen_input")
        info = dict(demo="xr/openxr_binding_modifier_demo", revision="f" * 40)
        page = godot_demos.panel(dict(godot=info))
        self.assertIn("Reference trial · Blocked", page)
        self.assertIn("Different source revision", page)
        self.assertIn("start_vr.gd", page)

    def test_screen_checks_are_independent(self):
        records = godot_demos.playtests()
        self.assertEqual(set(records), set(godot_demos.index()["demos"]))
        for mode, count in (("input", 107), ("limited", 15), ("observed", 5), ("blocked", 13)):
            self.assertEqual(len(list(godot_demos.find(play_mode=mode))), count)
        rtc = next(godot_demos.find("webrtc_minimal", trial_mode="blocked", play_mode="observed"))
        self.assertIn("automatic greetings", rtc["play"]["result"])
        self.assertIn("guest disconnection", records["networking/webrtc_signaling"]["result"])
        self.assertEqual(next(godot_demos.find("diagonal seam", play_mode="input"))["demo"],
                         "viewport/dynamic_split_screen")
        self.assertEqual(list(godot_demos.find("diagonal seam", play_mode="blocked")), [])
        demo = "gui/gd_paint"
        self.assertIn("revision unknown", records[demo]["environment"])
        self.assertIn("remote cursor", records["3d/navigation_mesh_chunks"]["environment"])
        self.assertEqual(godot_demos.play_mode({"godot": {"demo": "../unknown"}}), "")
        self.assertNotIn("Screen check", godot_demos.panel({"godot": {"kind": "runtime"}}))
        sample = next(godot_demos.find("mobile/multitouch_view", trial_mode="interaction",
                                       play_mode="limited"))
        self.data.update(url=sample["url"])
        self.info.update(demo=sample["demo"], revision=sample["revision"],
                         components="Touch helper", rights_review="Reviewed helper license",
                         behavior="Drag moved marker.", edge_case="Cancel released contact.")
        self.assertEqual(self.review(), "Missing")
        self.assertIn(sample["play"]["result"], self.rows()[0][4])

    def test_scope_and_candidates(self):
        def scope():
            return [r[3] for r in game_checks.inventory(self.root) if r[1] == "godot.reuse"]
        record = dict(name="Trial", reason="Compare effort", url=self.data["url"],
                      godot=dict(kind="system", revision="<tag>"))
        (self.root / "asset-candidates.json").write_text(json.dumps([record]))
        self.assertEqual(scope(), [])
        page = asset_library.render(self.root, {}, False, "", dashboard.preview)[1]
        self.assertIn('data-godot="Game system"', page)
        self.assertIn('data-field="godot"', page)
        self.assertNotIn('data-field="play"', page)
        self.assertIn("&lt;tag&gt;", page)
        self.assertFalse(any(r[0] == "Studio" for r in game_checks.inventory(self.root)))
        Path("project.godot").write_text("config_version=5")
        self.assertEqual(scope(), ["Missing"])
        Path("project.godot").unlink()
        (self.root / "progress.md").write_text("- Engine: Godot 4.6")
        (self.root / "checklist.md").write_text("- godot.reuse | Verified | Used native focus after trial")
        self.assertEqual(scope(), ["Verified"])

    def test_notice_draft_and_drift(self):
        self.assertEqual(self.review(), "Verified")
        dashboard.generate(self.root)
        self.assertIn("Example license text", (self.root / "THIRD_PARTY_NOTICES.draft.md").read_text())
        self.assertIn('data-godot="Runtime plugin"', (self.root / "asset-library.html").read_text())
        self.assertEqual(len(self.rows()), 1)
        Path("trial.txt").write_text("New trial")
        self.assertEqual(self.rows()[0][3], "Needs verification")
        self.info["passed"] = False
        self.assertEqual(self.review(), "Missing")
        self.info["passed"] = True
        self.info["proof"] = "../proof.txt"
        self.assertEqual(self.review(), "Missing")

    def test_store_import_needs_metadata_and_native_review(self):
        self.info["kind"] = "native"
        self.assertEqual(self.review(), "Missing")
        self.info["binary_review"] = "Compared release hashes and ran the Linux x86_64 build"
        self.assertEqual(self.review(), "Verified")
        self.data.pop("godot")
        self.data["license"] = "CC0-1.0"
        for url in ("https://store.godotengine.org/example", "https://godotengine.org/asset-library/asset/1"):
            self.data["url"] = url
            self.assertEqual(self.review(), "Missing")
            self.assertIn("Godot type", self.rows()[0][4])
        self.data["url"] = "https://example.org/asset"
        self.assertEqual(self.review(), "Verified")

    def test_architecture_and_save_even_on_cc0(self):
        self.data["license"] = "CC0-1.0"
        self.info["impact"] = "architecture"
        self.assertEqual(self.review(), "Missing")
        self.data["approval"] = "Owner decision 3"
        self.info["impact"] = "both"
        self.assertEqual(self.review(), "Missing")
        self.info["migration"] = "Old save and restore passed"
        self.assertEqual(self.review(), "Verified")
        self.info["revision"] = "v3"
        self.assertEqual(self.rows()[0][3], "Needs verification")

    def test_code_delegation_is_narrow(self):
        for field, value in (("code_only", False), ("notice_only", False), ("kind", "asset"),
                             ("notice_review", "TBD"), ("kind", "native")):
            with self.subTest(field=field, value=value):
                old = self.info[field]
                self.info[field] = value
                self.assertEqual(self.review(), "Missing")
                self.info[field] = old
        Path("credits.txt").write_text("Short credit only")
        self.assertEqual(self.review(), "Missing")
        self.data.pop("godot")
        self.assertEqual(self.review(), "Missing")
