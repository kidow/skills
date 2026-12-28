import json
import tempfile
import unittest
from pathlib import Path

import balance_lab
import dashboard
import game_checks
import playtests


def verified_playtests(root):
    checks = {key: dict(source="owner", scene="Dodge the gate", build="v2",
                        observed="Dodged then retried", feedback="Wanted a faster route",
                        decision="keep", reason="The detour was worth trying")
              for key in playtests.QUESTIONS}
    (root / "playtests.json").write_text(json.dumps(dict(checks=checks)))
    return checks


class PlaytestTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "docs/game"
        self.root.mkdir(parents=True)
        (self.root / "progress.md").write_text("- Version: v2\n- Genre: puzzle\n")
        self.checks = verified_playtests(self.root)

    def states(self, **kwargs):
        (self.root / "playtests.json").write_text(json.dumps(dict(checks=self.checks)))
        return {k[5:]: s for _, k, _, s, _ in playtests.inspect(self.root, **kwargs)[3]}

    def test_phases(self):
        self.checks = {}
        for phase, count in zip(playtests.discovery.PHASES, (0,3,6,9)):
            (self.root / "discovery.json").write_text(json.dumps(dict(phase=phase)))
            self.assertEqual(list(self.states().values()).count("Missing"), count)
        self.assertNotIn("Later", self.states(release=True).values())
        (self.root / "quality.json").write_text(json.dumps(dict(current=dict(sha256="a"*64))))
        self.assertNotIn("Later", self.states().values())

    def test_feedback_and_decisions(self):
        self.checks["core"]["source"] = "runtime"
        self.checks["control"]["source"] = "runtime"
        self.checks["failure"] = dict(decision="exclude",reason="TBD")
        self.checks["memory"] = dict(decision="block")
        self.checks["choice"]["decision"] = "minor"
        self.checks["repetition"]["decision"] = "fixed"
        states = self.states()
        self.assertEqual(states["control"], "Verified")
        for key in ("core","failure","memory","choice","repetition"):
            self.assertEqual(states[key], "Missing")
        self.checks["failure"]["reason"] = "Open building mode has no losing condition"
        self.checks["choice"]["next"] = "Observe the other path on a second run"
        self.checks["repetition"].update(before="Identical gate",change="Added a shortcut")
        states = self.states()
        self.assertEqual(states["failure"], "N/A")
        self.assertEqual(states["choice"], "Verified")
        self.assertEqual(states["repetition"], "Verified")

    def test_evidence_and_links(self):
        observation = dict(task="Gate",sessions=2,completed=1,retried=1,fun="Dodge <trap>",
                           confusion="Door",retry="Beat time",next="Change the door")
        path = self.root / "balance.json"
        path.write_text(json.dumps(dict(build="v2", observations=[observation])))
        self.checks["core"]["session"] = balance_lab.inspect(self.root).playtest_digest
        self.checks["control"].update(build="v1", observed="<script>test</script>")
        self.assertEqual(self.states()["control"], "Needs verification")
        self.checks["control"].update(reviewed_for="v2",reuse="Only credits changed")
        self.assertEqual(set(self.states().values()), {"Verified"})
        self.assertEqual(set(self.states(stale=True).values()), {"Needs verification"})
        dashboard.generate(self.root)
        page = (self.root / "playtests.html").read_text()
        self.assertIn("Dodge &lt;trap&gt;", page)
        self.assertNotIn("<script>test", page)
        self.assertIn('id="play.core"', page)
        self.assertIn('href="playtests.html#play.core"', (self.root / "dashboard.html").read_text())
        path.unlink()
        self.assertEqual(self.states()["core"], "Needs verification")
        self.assertEqual(self.states()["choice"], "Verified")

    def test_bad_input_and_preservation(self):
        (self.root / "playtests.json").write_text('{"checks": {}, "checks": {}}')
        rows = [r for r in game_checks.inventory(self.root) if r[0]=="Playtests"]
        self.assertEqual(len(rows),10)
        self.assertTrue(all(r[3]=="Missing" for r in rows))
        page = self.root / "playtests.html"
        page.write_text("Mine")
        with self.assertRaisesRegex(ValueError,"Preserved"):
            dashboard.generate(self.root)
        self.assertEqual(page.read_text(),"Mine")

    def test_questions_match_skill(self):
        skill = (Path(__file__).resolve().parents[1] / "SKILL.md").read_text()
        self.assertEqual(len(playtests.QUESTIONS), 10)
        for _, _, question, _ in playtests.QUESTIONS.values():
            self.assertIn(question, skill)
