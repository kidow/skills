"""Exercise offline multiplayer gates with synthetic summaries only."""
import json
import tempfile
import unittest
from pathlib import Path

import dashboard
import game_checks
import multiplayer
from test_discovery import example


class MultiplayerTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.root = self.base / "docs/game"
        self.root.mkdir(parents=True)
        (self.root / "progress.md").write_text("- Genre: horror\n- Version: v1\n")
        self.scope = dict(play="online", players=[2, 4], modes=["cooperative", "extraction"],
                          voice="off", spectators=False, steam=True, entry="private",
                          communication="Context pings", flow="Lobby to salvage to return",
                          rules="Bank scrap on return", architecture="Player host, end on exit",
                          operations="Four seats in one hosted room", steam_plan="Steam relay and invites",
                          replication="Host owns loot, clients show claim receipts")
        self.delivery = dict(online=True, targets=["PC"], ai=False, public=False,
                             content="code", code_reason="One room", balance="play")
        self.run = dict(covers=["human"], build="v1", players=2, humans=2,
                        observed="Decided to leave together", passed=True, setup="devices",
                        feedback="The return call mattered, but the exit was unclear")
        self.runs = [self.run]
        self.write("delivery", self.delivery)
        self.write("quality", {"current": {"build": "v1", "sha256": "c" * 64}})
        (self.base / "test.txt").write_text("Test fixture")

    def write(self, name, value):
        (self.root / (name + ".json")).write_text(json.dumps(value))

    def report(self, sign=False):
        self.write("multiplayer", self.scope)
        self.write("multiplayer-tests", self.runs)
        report = multiplayer.inspect(self.root)
        if sign:
            self.assertEqual(len(report.runs), len(self.runs), report.rows)
            for run, (_, stamp) in zip(self.runs, report.runs):
                run["reviewed"] = stamp
            return self.report()
        return report

    def statuses(self, sign=False):
        rows = self.report(sign).rows
        self.assertEqual(len(set(r[1] for r in rows)), len(rows))
        return {k: s for _, k, _, s, _ in rows}

    def test_mode_guide_parity(self):
        guides = game_checks.REF / "multiplayer/modes"
        self.assertEqual(set(multiplayer.MODES), {p.stem for p in guides.glob("*.md")})
        self.scope.update(modes=["party", "asymmetric", "hide-and-seek", "pvp"])
        rows = self.statuses()
        self.assertTrue(all("mp.mode." + m in rows for m in self.scope["modes"]))
        self.assertNotIn("mp.mode.cooperative", rows)

    def test_legacy_and_scope(self):
        self.assertFalse(multiplayer.inspect(self.root).rows)
        self.scope = {"play": "pending"}
        self.assertEqual(self.statuses(), {"mp.scope": "Missing"})
        self.scope = {"play": "solo", "reason": "TBD"}
        self.assertEqual(self.statuses()["mp.scope"], "Missing")
        self.scope["reason"] = "Solo campaign with cloud saves"
        self.runs = []
        self.assertEqual(self.statuses(), {"mp.scope": "N/A"})

    def test_feature_matrix(self):
        rows = self.statuses()
        self.assertIn("mp.mode.cooperative", rows)
        self.assertIn("mp.mode.extraction", rows)
        self.assertIn("mp.steam", rows)
        self.assertEqual(rows["mp.steam_plan"], "Verified")
        self.assertFalse({"mp.voice", "mp.spectator", "mp.queue", "mp.release-local"} & rows.keys())
        self.scope.update(play="hybrid", spectators=True, voice="radio", entry="queue")
        self.scope["modes"].append("local-multiplayer")
        self.assertIn("Steam Voice", next(row[2] for row in self.report().rows if row[1] == "mp.voice"))
        self.assertTrue({"mp.voice", "mp.spectator", "mp.queue", "mp.safety",
                         "mp.release-local", "mp.release-online"} <= self.statuses().keys())
        self.delivery["online"] = False
        self.write("delivery", self.delivery)
        self.assertEqual(self.statuses()["mp.scope"], "Missing")

    def test_local_full_path(self):
        self.scope.update(play="local", steam=False, modes=["local-multiplayer", "party"])
        del self.scope["entry"]
        self.run.update(covers=["human", "balance", "mode.party", "mode.local-multiplayer", "release-local"],
                        setup="couch", sha256="c" * 64, evidence="test.txt", balance="Roles swapped, no exits")
        rows = self.statuses(True)
        self.assertNotIn("mp.network", rows)
        self.assertEqual(set(rows.values()), {"Verified"})
        self.write("quality", {"current": {"build": "v1", "sha256": "d" * 64}})
        rows = self.statuses()
        self.assertEqual(rows["mp.release-local"], "Needs verification")
        self.assertEqual(rows["mp.human"], "Verified")

    def test_human_gate(self):
        self.write("discovery", dict(example("priority-selection"), phase="prototype",
                                     **example("prototype-experiments")))
        for setup, humans in (("simulation", 2), ("processes", 1), ("couch", 2)):
            self.run.update(setup=setup, humans=humans)
            self.assertEqual(self.statuses(True)["mp.human"], "Missing")
        def prototype():
            return next(r[3] for r in game_checks.inventory(self.root) if r[1] == "discovery.prototype")
        self.assertEqual(prototype(), "Needs verification")
        self.run.update(setup="processes", humans=2)
        self.assertEqual(self.statuses(True)["mp.human"], "Verified")
        self.assertEqual(prototype(), "Verified")
        self.scope["operations"] = "Revised cost estimate"
        self.assertEqual(self.statuses()["mp.human"], "Verified")
        self.scope["rules"] = "Only the carrier keeps loot"
        self.assertEqual(self.statuses()["mp.human"], "Needs verification")

    def test_real_candidate_and_measurements(self):
        self.run.update(covers=["network", "release-online"], sha256="c" * 64, setup="processes",
                        conditions="Two clients, relay", evidence="test.txt")
        rows = self.statuses(True)
        self.assertEqual(rows["mp.network"], "Missing")
        self.assertNotEqual(rows["mp.release-online"], "Verified")
        self.run.update(metrics={"rtt_ms": 60, "loss_pct": 1, "kbps": 250}, setup="devices")
        rows = self.statuses(True)
        self.assertEqual(rows["mp.network"], "Verified")
        self.assertEqual(rows["mp.release-online"], "Verified")
        (self.base / "test.txt").write_text("New trace")
        self.assertEqual(self.statuses()["mp.network"], "Needs verification")
        self.run.update(evidence="../outside")
        self.assertEqual(self.statuses(True)["mp.release-online"], "Needs verification")
        self.run.update(passed=False)
        self.assertEqual(self.statuses()["mp.network"], "Missing")

    def test_invalid_data(self):
        self.runs.append(self.run)
        self.assertEqual(self.statuses(), {"mp.scope": "Missing"})
        self.runs.pop()
        for metrics in ({"rtt_ms": True}, {"loss_pct": 101}, {"kbps": float("nan")}):
            self.run["metrics"] = metrics
            self.assertEqual(self.statuses(), {"mp.scope": "Missing"})
        self.runs.clear()
        self.scope["modes"] = ["unknown"]
        self.assertEqual(self.statuses(), {"mp.scope": "Missing"})

    def test_role_outcomes(self):
        self.run["outcomes"] = [{"role": "Scout <1>", "starts": 8, "wins": 5, "exits": 1}]
        self.report(True)
        dashboard.generate(self.root)
        html = (self.root / "multiplayer.html").read_text()
        self.assertIn("Scout &lt;1&gt;", html)
        self.assertIn("5 / 8 (62.5%)", html)
        self.assertIn("1 / 8 (12.5%)", html)
        self.run["outcomes"][0]["starts"] = 0
        self.assertEqual(self.statuses(), {"mp.scope": "Missing"})

    def test_page_and_checklist(self):
        self.run["observed"] = "Meet <script>outside</script>"
        self.report(True)
        dashboard.generate(self.root)
        main = (self.root / "dashboard.html").read_text()
        page = (self.root / "multiplayer.html").read_text()
        self.assertIn('href="multiplayer.html"', main)
        self.assertIn("mp.human", main)
        self.assertIn("mp.human", page)
        self.assertIn("&lt;script&gt;outside", page)
        self.assertNotIn("<script>", page)
        (self.root / "multiplayer.html").write_text("Handwritten")
        with self.assertRaises(ValueError):
            dashboard.generate(self.root)
        self.assertEqual((self.root / "multiplayer.html").read_text(), "Handwritten")
