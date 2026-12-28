import json
import os
import game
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

    @unittest.skipUnless(__import__("importlib.util").util.find_spec("PIL"), "Pillow required")
    def test_microsprite(self):
        import microsprite as ms
        from PIL import Image
        layers = {"body": [Image.new("RGBA", (16, 16), color) for color in ("red", "green")],
                  "gear": [Image.new("RGBA", (16, 16)) for _ in range(2)]}
        data = ms.build(layers, [{"name":"idle","from":0,"to":1}], [150,50])
        entries = []
        for name in ("hero", "mob"):
            path = self.project / (name+".microsprite")
            path.write_text(json.dumps(data))
            ms.export(path, self.project)
            with self.assertRaises(ValueError):
                ms.export(path, self.project)
            entries.append(dict(name=name, source=name+".png", category="Characters",
                                microsprite=dict(project=path.name, resource=name+".tres",
                                                 actions="idle loop", anchor="8,15", engine_test="Test fixture")))
        (self.root/"asset-library.json").write_text(json.dumps(entries))
        dashboard.generate(self.root)
        html = (self.root/"asset-library.html").read_text()
        self.assertIn("Microsprite", html)
        self.assertIn("[150, 50]", html)
        self.assertIn('"duration": 0.5', (self.project/"hero.tres").read_text())
        items = {e["source"]: dict(status="Verified", snapshot=dict(microsprite=e["sprite_snapshot"]))
                 for e, _, _ in asset_library.load(self.root) if "sprite_snapshot" in e}
        (self.root/"review.json").write_text(json.dumps(dict(items=items)))
        def states():
            return [r[3] for r in game_checks.inventory(self.root) if r[0] == "Pixel animation"]
        self.assertEqual(states(), ["Verified", "Verified"])
        data["durations"].reverse()
        path.write_text(json.dumps(data))
        self.assertEqual(states(), ["Verified", "Needs verification"])
        data["tags"][0]["to"] = 2
        path.write_text(json.dumps(data))
        self.assertIn("tag", list(asset_library.load(self.root))[1][0]["sprite_note"])
        (self.project/"hero.png").unlink()
        self.assertEqual(states()[0], "Missing")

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

    def test_voice_library(self):
        voice = dict(speaker="Inn <keeper>", line="inn.welcome", locale="ko",
                     text="어서 오세요", original="Welcome", emotion="Warm",
                     takes={"A": "proof/missing.wav"})
        entry = dict(name="Arrival", category="Voices", source="arrival.wav",
                     planned=True, voice=voice)
        path = self.root / "asset-library.json"
        path.write_text(json.dumps([entry]))
        dashboard.generate(self.root)
        html = (self.root / "asset-library.html").read_text()
        for text in ("어서 오세요", "Welcome", "Inn &lt;keeper&gt;", "Audio unavailable",
                     'data-field="locale"', 'data-speaker="Inn &lt;keeper&gt;"'):
            self.assertIn(text, html)
        self.assertIn("Missing", html)
        path.write_text(json.dumps([entry, dict(entry, source="second.wav")]))
        with self.assertRaisesRegex(ValueError, "Duplicate dialogue"):
            list(asset_library.load(self.root))

    def test_voice_change_reopens_only_affected_line(self):
        before = Path.cwd()
        self.addCleanup(os.chdir, before)
        os.chdir(self.project)
        Path("audio").mkdir()
        for path in ("audio/a.wav", "audio/b.wav", "ref.wav", "rules.md"):
            Path(path).write_bytes(b"fixture")
        groups = {"Voices": dict(sources=["audio"], references=["rules.md"])}
        voice = dict(speaker="Host", line="a", locale="en", text="Hi", emotion="Calm",
                     reference="ref.wav")
        entry = dict(name="Arrival", source="audio/a.wav", category="Voices", voice=voice)
        path = self.root / "asset-library.json"
        path.write_text(json.dumps([entry]))
        first = game.review_snapshot(groups)
        voice["text"] = "Hello"
        path.write_text(json.dumps([entry]))
        second = game.review_snapshot(groups)
        self.assertNotEqual(first["audio/a.wav"], second["audio/a.wav"])
        Path("ref.wav").write_bytes(b"updated")
        last = game.review_snapshot(groups)
        self.assertNotEqual(last["audio/a.wav"], second["audio/a.wav"])
        self.assertEqual(first["audio/b.wav"], last["audio/b.wav"])

    def test_audio_filters_and_checklist(self):
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(self.project)
        entries = [
            dict(name="Door", source="door.wav", category="Audio",
                 sfx=dict(trigger="Close", tool="Earshot", design="door/shut")),
            dict(name="Gasp", source="gasp.wav", category="Audio", planned=True,
                 sfx=dict(trigger="Alarm", kind="reaction", tool="Earshot",
                          speaker="Guard <1>", emotion="Startled", design="gasp/breath")),
            dict(name="Run", source="run.wav", category="Voices",
                 voice=dict(tool="Mirli", speaker="Guard <1>", line="guard.run",
                            emotion="Alarmed", text="Run!", locale="en")),
            dict(name="Theme", source="theme.wav", category="Audio")]
        for item in entries:
            Path(item["source"]).write_bytes(b"fixture")
        Path("rules.md").write_text("Listen in play")
        library = self.root / "asset-library.json"
        library.write_text(json.dumps(entries))
        groups = {"Audio": dict(sources=[e["source"] for e in entries], references=["rules.md"])}
        snapshots = game.review_snapshot(groups)
        items = {k: dict(snapshot=v, status="Verified") for k, v in snapshots.items()}
        (self.root / "review.json").write_text(json.dumps(dict(items=items)))
        dashboard.generate(self.root)
        html = (self.root / "asset-library.html").read_text()
        for label in ('data-field="kind"', 'data-field="tool"', 'data-kind="Wordless reaction"',
                      'data-tool="Mirli"', 'data-tool="Earshot"', 'gasp/breath', 'Guard &lt;1&gt;'):
            self.assertIn(label, html)
        self.assertNotIn("Guard <1>", html)
        self.assertEqual(html.count('data-speaker="Guard &lt;1&gt;"'), 2)
        self.assertIn("Game audio", (self.root / "dashboard.html").read_text())

        def results():
            rows = [r for r in game_checks.inventory(self.root) if r[0] == "Game audio"]
            self.assertEqual(len(rows), 3)
            return {r[1]: r[3] for r in rows}

        expected = dict.fromkeys(("door.wav", "gasp.wav", "run.wav"), "Verified")
        self.assertEqual(results(), expected)
        entries[1]["sfx"]["layers"] = {"Test": "proof/extra.wav"}
        library.write_text(json.dumps(entries))
        self.assertEqual(game.review_snapshot(groups), snapshots)
        entries[1]["sfx"]["emotion"] = "Exhausted"
        library.write_text(json.dumps(entries))
        expected["gasp.wav"] = "Needs verification"
        self.assertEqual(results(), expected)
        changed = game.reconcile(game.review_snapshot(groups), items)
        self.assertEqual([k for k, v in changed.items() if v["status"] == "Pending"], ["gasp.wav"])
        Path("gasp.wav").unlink()
        self.assertEqual(results()["gasp.wav"], "Missing")

    def test_pixel_audition_and_master(self):
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(self.project)
        for name in ("master.wav", "a.wav", "b.wav"):
            Path(name).write_bytes(name.encode())
        pair = {"Earshot": "a.wav", "Jsfxr": "b.wav"}
        decision = {}
        cue = dict(trigger="Jump", tool="Earshot", variants=pair, pixel_ab=decision)
        entry = dict(category="Audio", name="Jump", source="master.wav", sfx=cue)
        Path("rules.md").write_text("Jump direction")
        groups = {"Audio": dict(sources=["master.wav"], references=["rules.md"])}

        def check(refresh=True):
            (self.root / "asset-library.json").write_text(json.dumps([entry]))
            if refresh:
                snap = game.review_snapshot(groups)["master.wav"]
                items = {"master.wav": dict(snapshot=snap, status="Verified")}
                (self.root / "review.json").write_text(json.dumps(dict(items=items)))
            rows = [r for r in game_checks.inventory(self.root) if r[0] == "Game audio"]
            self.assertEqual(len(rows), 1)
            return rows[0][3]

        self.assertEqual(check(), "Needs verification")
        decision.update(choice="Earshot", approval="Owner chose A")
        self.assertEqual(check(), "Verified")
        decision.update(choice="Jsfxr", approval="Owner chose B <jump>")
        self.assertEqual(check(), "Needs verification")
        cue.update(tool="jsfxr", reason="Shorter pitch sweep")
        self.assertEqual(check(), "Needs verification")
        params = dict(wave_type=1, p_base_freq=.5, p_env_attack=0, p_env_sustain=.1, p_env_decay=.2)
        cue["jsfxr"] = dict(version="1.4.1", preset="jump", mode="wav", params=params)
        self.assertEqual(check(), "Verified")
        dashboard.generate(self.root)
        html = (self.root / "asset-library.html").read_text()
        for label in ('data-tool="Jsfxr"', "Compare Earshot and Jsfxr", "p_base_freq",
                      "a.wav", "b.wav", "Owner chose B &lt;jump&gt;"):
            self.assertIn(label, html)
        self.assertIn("WAV master", html)
        recipe = cue["jsfxr"]
        del recipe["mode"]
        self.assertEqual(check(), "Verified")
        recipe["mode"] = "auto"
        self.assertEqual(check(), "Needs verification")
        recipe["mode"] = "runtime"
        for field, value in (("benefit", "Continuous timbre changes"),
                             ("mapping", "Charge 0 to 1 controls duty cycle"),
                             ("playback", "Checked rapid charge releases on device"),
                             ("runtime_approval", "Owner approved live charge synthesis")):
            self.assertEqual(check(), "Needs verification")
            recipe[field] = value
        self.assertEqual(check(), "Verified")
        dashboard.generate(self.root)
        self.assertIn("Runtime synthesis · WAV preview", (self.root / "asset-library.html").read_text())
        recipe["mapping"] = "Charge controls decay"
        self.assertEqual(check(False), "Needs verification")
        self.assertEqual(check(), "Verified")
        params["p_base_freq"] = .6
        self.assertEqual(check(False), "Needs verification")
        self.assertEqual(check(), "Verified")
        Path("b.wav").write_bytes(b"replacement")
        self.assertEqual(check(False), "Needs verification")
        Path("b.wav").write_bytes(b"a.wav")
        self.assertEqual(check(), "Needs verification")
        Path("b.wav").unlink()
        self.assertEqual(check(), "Needs verification")

    def test_audio_production_issues_survive_verified_rows(self):
        source = "sound.wav"
        (self.project / source).write_bytes(b"fixture")
        def result(**fields):
            cue = dict(trigger="On entry", **fields)
            entry = dict(name="Alert", source=source, category="Audio", sfx=cue)
            (self.root / "asset-library.json").write_text(json.dumps([entry]))
            items = {source: dict(status="Verified", snapshot=dict(sfx=cue))}
            row, _, status = next(asset_library.load(self.root, items))
            return status, row["audio_note"]

        for values in ({}, dict(tool="Earshot", temporary=True), dict(tool="Foley", reason="TBD"),
                       dict(tool="Earshot", kind="reaction", speaker="Scout")):
            status, note = result(**values)
            self.assertEqual(status, "Needs verification")
            self.assertTrue(note)
        self.assertEqual(result(tool="Foley", reason="Approved existing stage recording")[0], "Verified")
        for values in (dict(kind="speech"), dict(temporary="false"), dict(tool=12)):
            with self.assertRaises(ValueError):
                result(**values)

    def test_unrecorded_source_is_not_assigned_the_default_tool(self):
        source = "sigh.wav"
        (self.project / source).write_bytes(b"fixture")
        entry = dict(name="Sigh", source=source, category="Audio", sfx=dict(trigger="Rest"))
        (self.root / "asset-library.json").write_text(json.dumps([entry]))
        dashboard.generate(self.root)
        page = (self.root / "asset-library.html").read_text()
        self.assertIn('data-tool="Unrecorded"', page)
        self.assertNotIn('data-tool="Earshot"', page)
        self.assertIn("Default for new work: Earshot", page)
        row = next(r for r in game_checks.inventory(self.root) if r[0] == "Game audio")
        self.assertEqual(row[3], "Needs verification")
        self.assertIn("Default for new work: Earshot", row[4])

    def test_no_earshot_dialogue_or_mixed_records(self):
        source = "speech.wav"
        (self.project / source).write_bytes(b"fixture")
        voice = dict(tool="Earshot", speaker="Mage", line="call", text="Go!", locale="en",
                     emotion="Loud", reason="Requested voice")
        record = dict(name="Call", source=source, category="Voices", voice=voice)
        path = self.root / "asset-library.json"
        path.write_text(json.dumps([record]))
        items = {source: dict(status="Verified", snapshot=dict(voice=voice))}
        entry, _, status = next(asset_library.load(self.root, items))
        self.assertEqual(status, "Needs verification")
        self.assertIn("speech", entry["audio_note"])
        path.write_text(json.dumps([dict(record, sfx=dict(trigger="Start"))]))
        with self.assertRaisesRegex(ValueError, "separate records"):
            list(asset_library.load(self.root))

    def test_bad_geometry(self):
        obj = self.project / "coin.obj"
        obj.write_text("v nan 0 1\nf 1 2 3\n")
        self.assertIsNone(asset_library.mesh(obj))
