import tempfile
import json
import test_quality_review
import accessibility
import unittest
from pathlib import Path

import game
import game_checks as checks
import readiness
import dashboard


class ChecklistTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.root = self.base / "docs/game"
        self.root.mkdir(parents=True)
        self.extra = self.root / "checklist.md"
        self.progress = self.root / "progress.md"

    def test_empty_and_hybrid(self):
        self.assertEqual(len(list(checks.inventory(self.root))), len(game.prompts()) + 46 + len(accessibility.CATALOG))
        self.progress.write_text("- Genre: Puzzle, horror + puzzle\n")
        dashboard.generate(self.root)
        html = (self.root / "dashboard.html").read_text()
        self.assertIn('href="#checklist"', html)
        self.assertEqual(html.count("<code>puzzle.design</code>"), 1)
        self.assertIn("horror.prototype", html)
        self.assertIn(f"Missing {90 + len(accessibility.CATALOG)}", html)
        self.progress.write_text("- Genre: <unknown>")
        self.assertIn("&lt;unknown&gt;", checks.panel(self.root))

    def test_all_guides(self):
        for guide in (checks.REF / "genres").glob("*.md"):
            self.progress.write_text("- Genre: " + guide.stem)
            rows = [r for r in checks.inventory(self.root) if r[0].startswith("Genre")]
            self.assertGreaterEqual(len(rows), 2, guide.name)
            self.assertTrue(all(r[1] and r[2] for r in rows))

    def test_reason_and_release(self):
        (self.root / "algorithms.json").write_text('{"excluded":"Fixed target input drill"}')
        (self.root / "ui-review.json").write_text('{"excluded":"Input drill has no interface"}')
        (self.root / "maps.json").write_text('{"excluded":"Fixed target drill without movement"}')
        (self.root / "accessibility.json").write_text(json.dumps({"checks": {
            k: {"excluded":"Synthetic fixture for unrelated release checks"} for k in accessibility.CATALOG}}))
        self.progress.write_text("- Genre: action\n- Version: v2")
        (self.root / "audit.md").write_text(game.checklist("Audit", game.prompts()).replace(
            "Open | PENDING", "Verified | review 3"))
        records = "- action.design | Verified | playtest 2\n- action.verification | Verified | replay 2\n"
        (self.root / "title-screen.json").write_text('{"mode":"direct"}')
        records += "- title | N/A | Owner approved direct - One tap practice, no menu choice\n"
        records += "".join(f"- title.{key} | Verified | build 3 run\n" for key in ("boot","research","return"))
        self.extra.write_text(records + "- story | N/A | TBD")
        with self.assertRaises(ValueError):
            checks.require(self.root)
        self.extra.write_text(records + "- story | N/A | Abstract target practice")
        with self.assertRaisesRegex(ValueError, "architecture.record"):
            checks.require(self.root)
        from test_architecture import verified_architecture
        verified_architecture(self.root)
        with self.assertRaisesRegex(ValueError, "25 unresolved"):
            checks.require(self.root)
        for name in ("a.png", "b.png"):
            (self.base / name).write_bytes(b"fixture")
        (self.root / "quality.json").write_text(json.dumps(test_quality_review.sample()))
        scope = dict(targets=["Desktop"], public=False, online=False, ai=False,
                     content="code", code_reason="One hard-coded arena", balance="play")
        (self.root / "delivery.json").write_text(json.dumps(scope))
        observed = dict(task="Dodge", sessions=1, completed=1, retried=1, fun="Quick steering",
                        confusion="Gate color", retry="Beat time", next="Retest gates")
        (self.root / "balance.json").write_text(json.dumps(dict(build="v2", observations=[observed])))
        review = readiness.inspect(self.root)
        records += "- delivery.scope | Verified | One arena @input:" + readiness.fingerprint(scope) + "\n"
        records += "- delivery.playtest | Verified | Owner run @input:" + review.balance.digest + "\n"
        for key, field in (("content", "code_reason"), ("build", "targets")):
            records += f"- delivery.{key} | Verified | Arena replay 2 @input:{readiness.fingerprint(scope[field])}\n"
        records += "- delivery.mechanics | Verified | Arena replay 2\n"
        self.extra.write_text(records + "- story | N/A | Abstract target practice\n" + test_quality_review.answers())
        from test_design_system import verified_system
        verified_system(self.root)
        from test_highlights import selection
        (self.root / "highlights.json").write_text(json.dumps(selection()))
        from test_game_security import verified_security
        verified_security(self.root)
        with self.assertRaisesRegex(ValueError, "10 unresolved"):
            checks.require(self.root)
        from test_playtests import verified_playtests
        verified_playtests(self.root)
        checks.require(self.root)
        html = checks.panel(self.root)
        self.assertIn("73 / 73", html)
        self.assertEqual(html.count("Abstract target practice"), 6)

    def test_scoped_recheck(self):
        path = self.base / "rules"
        path.write_text("before")
        answer = "Verified", "replay 3 @sha256:" + game.file_digest(path) + ":rules"
        self.assertEqual(checks.evaluate(self.root, answer)[0], "Verified")
        path.write_text("after")
        self.assertEqual(checks.evaluate(self.root, answer)[0], "Needs verification")
        self.assertEqual(checks.evaluate(self.root, ("Verified", "file:missing"))[0],
                         "Needs verification")
