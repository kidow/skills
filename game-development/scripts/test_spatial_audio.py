"""Spatial review fixtures exercise records and rendering, never real plugin quality."""
import json
from pathlib import Path
import tempfile
import unittest
import wave

import dashboard
import game_checks
import multiplayer
import spatial_audio


class SpatialTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name)
        self.root = self.base / "docs/game"
        self.root.mkdir(parents=True)
        self.path = self.root / "spatial-audio.json"
        self.checks = self.root / "checklist.md"
        (self.root / "progress.md").write_text("- Genre: horror")
        self.scope = dict(targets=["Desktop", "Phone"], content="code", code_reason="One scene",
                          balance="play", online=False, public=False, ai=False)
        (self.root / "delivery.json").write_text(json.dumps(self.scope))
        self.shared = multiplayer.Report()
        for i, name in enumerate(("a.wav", "b.wav")):
            with wave.open(str(self.base / name), "wb") as file:
                file.setparams((2, 2, 48000, 0, "NONE", "uncompressed"))
                file.writeframes(bytes([i, 0, i, 0]) * 48000)
        target = dict(renderer="engine", budget="Mixer below 2 ms", observed="1 ms",
                      fallback="Replayed native mix after switching device", passed=True)
        self.data = dict(mode="compare", scene="Door <test>", device="Headphones", build="Trial 4",
                         route="Turn and walk", conditions="Same gain and inputs",
                         engine=dict(clip="a.wav", mix_ms=1, frame_ms=11, underruns=0, observed="Left"),
                         steam_audio=dict(clip="b.wav", mix_ms=1.5, frame_ms=12, underruns=0, observed="Right"),
                         integration="Plugin trial 4 dynamic door", targets={"Desktop": dict(target), "Phone": dict(target)})

    def inspect(self):
        self.path.write_text(json.dumps(self.data))
        return spatial_audio.inspect(self.root, self.scope, self.shared,
                                     game_checks.records(self.checks), game_checks.evaluate)

    def statuses(self):
        return {row[1]: row[3] for row in self.inspect().rows}

    def complete(self, choice="steam_audio"):
        self.data.update(choice=choice, approval="Owner decision 7", reason="Clearer direction",
                         approved_pair=self.inspect().pair)
        self.data["targets"]["Desktop"]["renderer"] = choice
        report = self.inspect()
        self.checks.write_text("".join(f"- {k} | Verified | Device playback 2 @input:{v}\n"
                                       for k, v in report.stamps.items()))
        self.assertEqual(set(self.statuses().values()), {"Verified"})

    def test_scope_and_legacy(self):
        self.assertFalse(any(r[1].startswith("spatial.") for r in game_checks.inventory(self.root)))
        self.data = {"mode": "pending"}
        self.assertEqual(self.statuses(), {"spatial.scope": "Missing"})
        self.data = {"mode": "excluded", "reason": "TBD"}
        self.assertEqual(self.statuses()["spatial.scope"], "Missing")
        self.data["reason"] = "Only menu confirmations"
        self.assertEqual(self.statuses()["spatial.scope"], "N/A")

    def test_decision_and_freshness(self):
        self.assertEqual(self.statuses()["spatial.decision"], "Missing")
        self.complete()
        self.data["targets"]["Phone"]["observed"] = "Retest 2"
        rows = self.statuses()
        self.assertEqual(rows["spatial.target.Phone"], "Needs verification")
        self.assertEqual(rows["spatial.target.Desktop"], "Verified")
        self.assertEqual(rows["spatial.decision"], "Verified")
        self.data["targets"]["Phone"]["passed"] = False
        self.assertNotEqual(self.statuses()["spatial.target.Phone"], "Verified")
        rows = {r[1]: r[3] for r in game_checks.inventory(self.root)}
        self.assertNotEqual(rows["spatial.target.Phone"], "Verified")
        (self.base / "a.wav").write_bytes(b"New take")
        self.assertEqual(self.statuses()["spatial.decision"], "Needs verification")

    def test_changed_comparison_and_target_scope(self):
        self.complete()
        self.scope["targets"].append("Handheld")
        rows = self.statuses()
        self.assertEqual(rows["spatial.target.Handheld"], "Missing")
        self.assertEqual(rows["spatial.target.Desktop"], "Verified")
        self.data["steam_audio"]["frame_ms"] = 22.4
        self.assertEqual(self.statuses()["spatial.decision"], "Needs verification")
        self.data["mode"] = "unsupported"
        self.assertEqual(self.statuses(), {"spatial.scope": "Missing"})

    def test_engine_and_modes(self):
        self.complete("engine")
        self.assertNotIn("spatial.integration", self.statuses())
        self.assertNotIn("spatial.voice", self.statuses())
        self.shared.scope.update(voice="proximity", modes=["pvp"])
        self.assertEqual(self.statuses()["spatial.voice"], "Missing")
        self.assertEqual(self.statuses()["spatial.fairness"], "Missing")
        self.data["targets"]["Phone"]["renderer"] = "steam_audio"
        self.assertNotEqual(self.statuses()["spatial.target.Phone"], "Verified")

    def test_invalid_inputs(self):
        for key, value in (("mix_ms", True), ("underruns", -1), ("frame_ms", float("nan")),
                           ("clip", "../a.wav"), ("clip", "b.wav"), ("clip", "missing.wav")):
            with self.subTest(key=key, value=value):
                old = self.data["engine"][key]
                self.data["engine"][key] = value
                self.assertEqual(self.statuses()["spatial.compare"], "Missing")
                self.data["engine"][key] = old
        self.data = {"mode": "unsupported", "reason": "Unavailable plugin on target"}
        self.assertEqual(self.statuses()["spatial.scope"], "Missing")
        self.data["compatibility"] = "No matching export ABI, test run 3"
        self.assertIn("spatial.compatibility", self.statuses())
        self.assertEqual(self.statuses()["spatial.target.Phone"], "Missing")

    def test_offline_panel(self):
        self.inspect()
        dashboard.generate(self.root)
        html = (self.root / "dashboard.html").read_text()
        self.assertIn('href="#spatial-audio"', html)
        self.assertIn("Door &lt;test&gt;", html)
        self.assertIn('src="../../a.wav"', html)
        self.assertIn('src="../../b.wav"', html)
        self.assertIn("<td>+0.5</td>", html)
        self.assertNotIn("<test>", html)
        self.assertIn("spatial.target.Phone", html)
        self.assertIn("spatial.decision", html)
