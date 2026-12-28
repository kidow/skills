"""Exercise the offline scope, game checks and release CLI on disposable projects."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

import candidate
import dashboard
import game
import game_checks
import quality_review
import readiness
import test_quality_review


class Project(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.project = Path(folder.name).resolve()
        self.root = self.project / "docs/game"
        self.root.mkdir(parents=True)
        self.progress = self.root / "progress.md"
        self.progress.write_text("- Genre: action\n- Version: v2\n")
        self.checklist = self.root / "checklist.md"
        self.scope = dict(targets=["Desktop"], public=False, online=False, ai=False,
                          content="code", code_reason="One hard-coded room", balance="play")
        self.lab = dict(build="v2", observations=[dict(task="Find exit", sessions=1, completed=1,
                        retried=1, fun="Quick turns", confusion="Sign", retry="Faster time", next="Test signs")])
        self.write("delivery", self.scope)
        self.write("balance", self.lab)
        self.quality = test_quality_review.sample()
        for name in ("a.png", "b.png"):
            (self.project / name).write_bytes(b"fixture")
        self.write("quality", self.quality)

    def write(self, name, value):
        (self.root / (name + ".json")).write_text(json.dumps(value))

    def statuses(self):
        return {k: status for _, k, _, status, _ in game_checks.inventory(self.root) if k}

    def development(self):
        reviewed = readiness.inspect(self.root)
        return ("- delivery.mechanics | Verified | Ran both routes\n"
                f"- delivery.build | Verified | Local launch @input:{readiness.fingerprint(self.scope['targets'])}\n"
                f"- delivery.scope | Verified | Brief 2 @input:{readiness.fingerprint(self.scope)}\n"
                f"- delivery.content | Verified | Room replay @input:{readiness.fingerprint(self.scope['code_reason'])}\n"
                f"- delivery.playtest | Verified | Owner review @input:{reviewed.balance.playtest_digest}\n")


class DevelopmentTests(Project):
    def test_reject_missing_and_generic_evidence(self):
        for reason in ("not tested", "excluded", "unverified", "N/A", "not run", "No evidence.",
                       "not yet tested on phone", "TODO: check build"):
            self.assertEqual(game_checks.evaluate(self.root, ("Verified", reason))[0], "Missing")
        self.assertEqual(sum(p.startswith(game_checks.CORE) for p in game.prompts()), 10)
        audit = game.checklist("Audit", game.prompts()).replace("Open | PENDING", "N/A | Outside this game")
        (self.root / "audit.md").write_text(audit)
        self.assertEqual(sum(s == "Missing" for _, k, _, s, _ in game_checks.inventory(self.root)
                             if not k), 10)
        with self.assertRaises(ValueError):
            game.check(audit, game.prompts())
        for name in ("file:../secret", "file:" + str(self.progress), "file:docs/game/../game/progress.md"):
            self.assertEqual(game_checks.evaluate(self.root, ("Verified", name))[0], "Needs verification")

    def test_scope_and_target_changes(self):
        self.checklist.write_text(self.development())
        self.assertEqual({k for k in self.statuses() if k.startswith("delivery.")},
                         {"delivery." + k for k in ("build", "mechanics", "scope", "content", "playtest")})
        self.write("delivery", dict(self.scope, public=True, targets=["Desktop", "Phone"]))
        results = self.statuses()
        for key in ("acquisition", "submission", "operations"):
            self.assertEqual(results["delivery." + key], "Missing")
        for key in ("online", "ai", "preservation", "balance"):
            self.assertNotIn("delivery." + key, results)
        self.assertEqual(results["delivery.build"], "Needs verification")
        self.assertEqual(results["delivery.scope"], "Needs verification")
        self.assertEqual(results["delivery.content"], "Verified")
        self.write("delivery", dict(self.scope, ai=True, online=True, balance="simulation"))
        results = self.statuses()
        for key in ("online", "operations", "preservation", "ai", "balance"):
            self.assertEqual(results["delivery." + key], "Missing")
        self.assertNotIn("delivery.acquisition", results)
        self.write("delivery", dict(self.scope, online="no"))
        self.assertNotEqual(self.statuses()["delivery.scope"], "Verified")

    def test_export_integrity_and_scope_switch(self):
        self.write("delivery", dict(self.scope, content="export"))
        self.write("content", dict(exports=["data.json"]))
        path = self.project / "data.json"
        path.write_text('[{"id":"exit","kind":"door"}]')
        digest = readiness.inspect(self.root).content.digest
        self.checklist.write_text(f"- delivery.content | Verified | Exit opens @input:{digest}")
        self.assertEqual(self.statuses()["delivery.content"], "Verified")
        path.write_text('[{"id":"exit","kind":"gate"}]')
        self.assertEqual(self.statuses()["delivery.content"], "Needs verification")
        path.write_text('[{"id":"exit","kind":"gate","refs":["absent"]}]')
        digest = readiness.inspect(self.root).content.digest
        self.checklist.write_text(f"- delivery.content | Verified | Exit opens @input:{digest}")
        self.assertEqual(self.statuses()["delivery.content"], "Needs verification")
        self.write("delivery", self.scope)
        (self.root / "content.json").unlink()
        self.assertEqual(self.statuses()["delivery.content"], "Needs verification")

    def test_balance_and_playtest_change_independently(self):
        self.write("delivery", dict(self.scope, balance="simulation"))
        self.lab.update(seed=3, trials=10, horizon=10, scenarios=[
            dict(name="Key", kind="drops", baseline=dict(target=1, chance_bp=1000, guarantee=0),
                 change=dict(guarantee=8))])
        self.write("balance", self.lab)
        digest = readiness.inspect(self.root).balance.simulation_digest
        self.checklist.write_text(self.development() + f"- delivery.balance | Verified | Cap at 8 @input:{digest}")
        self.assertEqual(self.statuses()["delivery.balance"], "Verified")
        self.lab["observations"][0]["fun"] = "Fast movement"
        self.write("balance", self.lab)
        self.assertEqual(self.statuses()["delivery.balance"], "Verified")
        self.assertEqual(self.statuses()["delivery.playtest"], "Needs verification")
        self.lab["seed"] += 1
        self.write("balance", self.lab)
        self.assertEqual(self.statuses()["delivery.balance"], "Needs verification")

    def test_unaffected_observation_retained_with_tracked_source(self):
        path = self.project / "rules.js"
        path.write_text("first")
        original = self.development()
        self.lab["build"] = "v1"
        self.write("balance", self.lab)
        self.checklist.write_text(self.development())
        self.assertEqual(self.statuses()["delivery.playtest"], "Needs verification")
        tracking = f"same rule @sha256:{game.file_digest(path)}:rules.js"
        self.checklist.write_text(self.development().replace("Owner review", "Owner review " + tracking))
        self.assertEqual(self.statuses()["delivery.playtest"], "Verified")
        path.write_text("second")
        self.assertEqual(self.statuses()["delivery.playtest"], "Needs verification")
        self.checklist.write_text(original)
        self.assertEqual(self.statuses()["delivery.playtest"], "Needs verification")

    def test_custom_loop_and_dashboard(self):
        self.progress.write_text("- Genre: custom\n- Version: v2")
        self.assertEqual(self.statuses()["custom.design"], "Missing")
        loop = "Spend <ore> to move until stranded"
        self.write("delivery", dict(self.scope, custom=loop))
        self.checklist.write_text("- custom.design | Verified | Brief @input:" + readiness.fingerprint(loop))
        self.assertEqual(self.statuses()["custom.design"], "Verified")
        dashboard.generate(self.root)
        html = (self.root / "dashboard.html").read_text()
        self.assertIn("&lt;ore&gt;", html)
        for key in ("systems", "content-review", "balance-lab", "playtest-insights",
                    "publishing", "marketing", "operations", "candidate"):
            self.assertIn(f'href="#{key}"', html)
            self.assertEqual(html.count(f'id="{key}"'), 1)

    def test_stale_issue(self):
        self.checklist.write_text("- quality.diagnosis | Verified | Replayed gate")
        self.quality["issues"] = [dict(self.quality["intended"], build="v1", symptom="Late opening",
                                       cause="Clock", change="Reset", result="Opens immediately")]
        self.write("quality", self.quality)
        self.assertEqual(self.statuses()["quality.diagnosis"], "Needs verification")
        self.quality["issues"][0]["build"] = "v2"
        self.write("quality", self.quality)
        self.assertEqual(self.statuses()["quality.diagnosis"], "Verified")


class ReleaseTests(Project):
    def setUp(self):
        super().setUp()
        self.artifact = self.project / "package"
        self.artifact.write_bytes(b"package v2")
        self.digest = game.candidate_digest(self.artifact)
        self.quality["current"]["sha256"] = self.digest
        self.write("quality", self.quality)
        self.report = self.root / "release-report.md"
        self.body = f"Build: v2\nSHA256 {self.digest}\n" + "".join(
            f"- Run | Desktop | {k} | Pass | v2 | {self.digest} | Observed {k} run 3\n" for k in candidate.RUNS)
        self.report.write_text(self.body)
        self.release = self.root / "release-checklist.md"
        self.rows = game.checklist("SHA256 " + self.digest, game.RELEASE).replace(
            "Open | PENDING", "Verified | package run 3")
        self.approve()

    def approve(self, note="Owner QA review 3"):
        self.release.write_text(self.rows + "Owner approved " + game.file_digest(self.report) + " | " + note)

    def test_report_bound_to_owner_decision(self):
        candidate.require(self.root, self.digest)
        self.report.write_text(self.body + "\nUpdated risk\n")
        with self.assertRaisesRegex(ValueError, "owner approval"):
            candidate.require(self.root, self.digest)
        for note in ("not approved", "file:absent", "pending"):
            self.approve(note)
            with self.assertRaisesRegex(ValueError, "owner approval"):
                candidate.require(self.root, self.digest)

    def test_dashboard_separates_recorded_approval_and_release_checklist(self):
        def panel():
            return candidate.panel(self.root, self.quality, self.scope, 1, game_checks.badge)
        self.assertIn("Owner approval recorded", panel())
        self.assertIn("8 / 8 recorded", panel())
        self.release.write_text(self.rows.replace("Verified", "N/A", 1))
        self.assertIn("7 / 8 recorded", panel())
        self.assertIn("Awaiting owner approval", panel())
        self.approve("not approved by owner")
        self.assertIn("Awaiting owner approval", panel())
        self.report.write_text(self.body.replace("Desktop", "<Phone>", 1))
        self.assertIn("&lt;Phone&gt;", panel())
        self.assertNotIn("<Phone>", panel())

    def test_fresh_runs_and_targets(self):
        for change in (self.body.replace(" | Pass |", " | Fail |", 1),
                       self.body.replace("| v2 |", "| v1 |", 1),
                       self.body.replace("Observed core run 3", "file:no-run-log"),
                       self.body.replace("Observed core run 3", "not tested"),
                       self.body.replace("device", "core"), self.body.split("- Run | Desktop | package")[0]):
            self.report.write_text(change)
            self.approve()
            with self.assertRaises(ValueError):
                candidate.require(self.root, self.digest)
        self.report.write_text(self.body)
        self.approve()
        self.write("delivery", dict(self.scope, targets=["Phone", "Desktop"]))
        with self.assertRaisesRegex(ValueError, "Phone"):
            candidate.require(self.root, self.digest)
        runs = self.body[self.body.index("- Run"):].replace("Desktop", "Phone")
        self.report.write_text(self.body + runs)
        self.approve()
        candidate.require(self.root, self.digest)

    def test_pinned_run_proof_changes(self):
        log = self.project / "run.log"
        log.write_text("Reinstalled on device")
        proof = f"file:run.log @sha256:{game.file_digest(log)}:run.log"
        self.report.write_text(self.body.replace("Observed device run 3", proof))
        self.approve()
        candidate.require(self.root, self.digest)
        log.write_text("Untested replacement")
        with self.assertRaisesRegex(ValueError, "device"):
            candidate.require(self.root, self.digest)

    def test_real_cli(self):
        audit = game.checklist("Audit", game.prompts()).replace("Open | PENDING", "Verified | review 3")
        (self.root / "audit.md").write_text(audit)
        self.write("title-screen", {"mode": "direct"})
        self.checklist.write_text(self.development() + test_quality_review.answers()
            + "- story | N/A | Abstract target practice\n"
            + "- title | N/A | Owner approved direct - Single touch start\n"
            + "".join(f"- {k} | Verified | playtest 2\n" for k in (
                "action.design", "action.verification", "title.boot", "title.research", "title.return")))
        groups = {"UI": {"references": ["a.png"], "sources": ["b.png"]}}
        before = Path.cwd()
        try:
            os.chdir(self.project)
            snapshot = game.review_snapshot(groups)
        finally:
            os.chdir(before)
        self.write("review", dict(families=groups, items={"b.png": dict(status="Verified",
                   snapshot=snapshot["b.png"], proof={"a.png": game.file_digest(self.project / "a.png")},
                   checks=[dict(rule="Size", observed="Match", passed=True)])}))

        def run():
            return subprocess.run([sys.executable, "-B", game.__file__, "release-check", "package"],
                                  cwd=self.project, capture_output=True, text=True, timeout=15)
        from test_design_system import verified_system
        verified_system(self.root)
        from test_highlights import selection
        self.write("highlights", selection())
        self.write("algorithms", dict(excluded="Fixed target input drill"))
        self.write("ui-review", dict(excluded="Input drill has no interface"))
        self.write("maps", dict(excluded="Stationary drill without routes"))
        from test_architecture import verified_architecture
        verified_architecture(self.root)
        from test_game_security import verified_security
        verified_security(self.root)
        import accessibility
        self.write("accessibility", {"checks": {
            k: {"excluded":"Synthetic fixture for unrelated release checks"} for k in accessibility.CATALOG}})
        self.assertIn("play.core", run().stderr)
        from test_playtests import verified_playtests
        verified_playtests(self.root)
        passed = run()
        self.assertEqual(passed.returncode, 0, passed.stderr)
        security_path = self.root / "security.json"
        saved = security_path.read_text()
        findings = json.loads(saved)
        findings["checks"]["package"]["result"] = "blocked"
        self.write("security", findings)
        self.assertIn("security.package", run().stderr)
        security_path.write_text(saved)
        code = self.project / "drill.py"
        original = code.read_text()
        code.write_text(original + "\n# revision")
        self.assertIn("architecture.drill", run().stderr)
        code.write_text(original)
        self.write("multiplayer", dict(play="local", players=[2, 2], modes=["local-multiplayer"],
                                      voice="off", steam=False, spectators=False,
                                      rules="Shared targets", flow="One round and replay",
                                      communication="Point to a target"))
        self.assertIn("mp.human", run().stderr)
        self.write("multiplayer", dict(play="solo", reason="Single player target practice"))
        self.assertEqual(run().returncode, 0)
        self.write("spatial-audio", dict(mode="pending"))
        self.assertIn("spatial.scope", run().stderr)
        self.write("spatial-audio", dict(mode="excluded", reason="Only menu cues and score confirmations"))
        self.assertEqual(run().returncode, 0)
        self.progress.write_text("- Genre: action\n- Version: v3")
        self.assertNotEqual(run().returncode, 0)
        self.progress.write_text("- Genre: action\n- Version: v2")
        self.report.unlink()
        self.assertIn("release-report.md", run().stderr)
        self.report.write_text(self.body)
        self.artifact.write_bytes(b"package v3")
        self.assertIn("changed candidate digest", run().stderr)
