"""Exercise balance simulations and their dashboard contract without a game install."""
import json
import tempfile
import unittest
from pathlib import Path

import balance_lab as lab


def sample():
    return {
        "build": "slice-4", "seed": 217, "trials": 100, "horizon": 12,
        "scenarios": [{
            "name": "First key", "kind": "drops",
            "baseline": {"chance_bp": 2000, "target": 1, "guarantee": 0},
            "change": {"guarantee": 10},
        }],
    }


class Mechanics(unittest.TestCase):
    def test_first_strike_and_dead_enemy_cannot_retaliate(self):
        row = {"kind": "encounter", "baseline": dict(player_hp=5, enemy_hp=10, damage=9,
               hit_bp=10000, retaliation=5), "change": {"damage": 10}}
        (old, new), unit = lab.simulate(row, 0, 3, 2)
        self.assertEqual(unit, "turns")
        self.assertEqual(old["lost"], 3)
        self.assertEqual(new["complete"], [1, 1, 1])
        self.assertEqual(new["lost"], 0)
        self.assertIn("No completions", lab.distribution("Baseline", old, 3, unit))

    def test_dry_streak_starts_over_after_each_success(self):
        p = dict(chance_bp=0, guarantee=2, target=2)
        self.assertEqual(lab.drops(p, [0]*3), ("unfinished", None))
        self.assertEqual(lab.drops(p, [0]*4), ("complete", 4))
        self.assertEqual(lab.drops(dict(p, guarantee=0), [0]*8), ("unfinished", None))
        self.assertEqual(lab.drops(dict(p, chance_bp=1), [0, 1, 1]), ("complete", 3))

    def test_offline_credit_and_fractional_price_round_up(self):
        p = dict(cash=0, rate=1, away=60, cap=2, price=3, gain=0, growth_bp=15000,
                 bonus=0, bonus_bp=0, target=2)
        # Credit 2, spend 3 on second 1 and ceil(4.5) on second 6.
        self.assertEqual(lab.income(p, [1]*6), ("complete", 6))
        self.assertEqual(lab.income(dict(p, cap=0), [1]*6), ("unfinished", None))
        self.assertEqual(lab.income(dict(p, cash=99), [1]*6), ("complete", 2))

    def test_paired_draws_and_deadline(self):
        row = sample()["scenarios"][0]
        (old, new), _ = lab.simulate(row, 4, 100, 9)
        self.assertEqual(old, new)
        self.assertGreater(old["unfinished"], 0)
        self.assertGreater(len(old["complete"]), 0)
        (old, new), _ = lab.simulate(row, 4, 100, 10)
        self.assertEqual(new["unfinished"], 0)
        self.assertTrue(all(t <= 10 for t in new["complete"]))
        self.assertEqual(len(old["complete"]) + old["unfinished"], 100)

    def test_nearest_rank_uses_finishers_only(self):
        bar = lab.distribution("Baseline", {"complete": list(range(10, 0, -1)),
                               "unfinished": 80, "lost": 10}, 100, "turns")
        self.assertIn("10/100", bar)
        self.assertIn("Median 5 · P90 9 · range 1–10 turns", bar)


class Dashboard(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.file = self.root / "balance.json"

    def read(self, data):
        self.file.write_text(json.dumps(data), encoding="utf-8")
        return lab.inspect(self.root)

    def test_missing_configuration(self):
        report = lab.inspect(self.root)
        self.assertFalse(report.configured)
        self.assertEqual(report.problems, [])
        self.assertEqual(report.digest, "")
        self.assertIn('id="balance-lab"', report.html)
        self.assertIn('id="playtest-insights"', report.html)

    def test_reproducible_report_and_digest(self):
        data = sample()
        report = self.read(data)
        self.assertFalse(report.problems)
        self.assertTrue(report.configured)
        self.assertEqual((report.scenarios, report.observations), (1, 0))
        self.assertEqual(report.build, "slice-4")
        self.file.write_text(json.dumps(data, indent=2, sort_keys=True), encoding="utf-8")
        self.assertEqual(report, lab.inspect(self.root))
        self.assertNotEqual(report.digest, self.read(dict(data, seed=218)).digest)

    def test_observations_stand_alone_and_are_escaped(self):
        row = dict(task="<script>", sessions=3, completed=1, retried=2, fun="Last hit",
                   confusion="Missed warning", retry="Wanted to master it", next="Show cue")
        data = dict(build="<start>", observations=[row])
        report = self.read(data)
        self.assertEqual((report.scenarios, report.observations), (0, 1))
        self.assertIn("&lt;script&gt;", report.html)
        self.assertIn("&lt;start&gt;", report.html)
        self.assertIn("Voluntary retries 2/3", report.html)
        for bad in [dict(retried=4), dict(completed=-1), dict(confusion=" "), dict(fun=None)]:
            self.assertTrue(self.read(dict(data, observations=[dict(row, **bad)])).problems)

    def test_external_model_is_data_only(self):
        row = dict(name="Prestige", command="<replay>", seed=4, trials=200, horizon="30 days",
                   baseline="80/200", candidate="90/200", evidence="run-4.csv")
        report = self.read(dict(build="custom", models=[row]))
        self.assertEqual((report.scenarios, report.observations), (1, 0))
        self.assertIn("Imported simulation", report.html)
        self.assertIn("&lt;replay&gt;", report.html)
        self.assertNotIn("<replay>", report.html)

    def test_invalid_scenarios(self):
        data = sample()
        row = data["scenarios"][0]
        cases = [dict(seed=True), dict(horizon=0), dict(trials=10000, horizon=101),
                 dict(scenarios=[row, row]), dict(scenarios=[]), dict(observations={}),
                 dict(scenarios=[dict(row, kind=[])]), dict(extra="bad")]
        for change in [{"x": 1}, {"target": 0}, {"chance_bp": 10001}, {"chance_bp": 2000},
                       {"target": 2, "chance_bp": 1}, {"guarantee": 1.2}]:
            cases.append(dict(scenarios=[dict(row, change=change)]))
        for case in cases:
            with self.subTest(case=case):
                report = self.read(dict(data, **case))
                self.assertTrue(report.configured and report.problems)
                self.assertEqual(report.digest, "")
                self.assertEqual(report.scenarios, 0)

    def test_bad_json_and_symlinks(self):
        for raw in ["{", '{"build":"a","build":"b"}', " " * 100001]:
            self.file.write_text(raw, encoding="utf-8")
            self.assertTrue(lab.inspect(self.root).problems)
        self.file.rename(self.root / "source")
        self.file.symlink_to("source")
        self.assertTrue(lab.inspect(self.root).problems)


if __name__ == "__main__":
    unittest.main()
