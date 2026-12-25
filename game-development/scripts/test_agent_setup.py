import os
import subprocess
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

import game
import test_plan


class AgentSetup(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(os.chdir, Path.cwd())
        os.chdir(temp.name)

    def test_empty_root_and_repeated_init(self):
        Path(".gitignore").touch()
        game.init(False)
        rules = Path("AGENTS.md")
        self.assertFalse(rules.exists())
        game.init(True)
        self.assertIn("Not run", rules.read_text())
        self.assertFalse(Path("CLAUDE.md").exists())
        rules.write_text("Hand edited")
        game.init(True)
        self.assertEqual(rules.read_text(), "Hand edited")

    def test_existing_game_without_instructions(self):
        Path("project.godot").touch()
        game.init(True)
        self.assertFalse(Path("AGENTS.md").exists())
        self.assertFalse(Path("CLAUDE.md").exists())

    def test_dangling_link_and_other_client(self):
        Path("AGENTS.md").symlink_to("absent.md")
        Path("CLAUDE.md").write_text("Manual instructions")
        game.init(True)
        self.assertFalse(Path("absent.md").exists())
        self.assertEqual(Path("CLAUDE.md").read_text(), "Manual instructions")

    def test_tiers(self):
        self.assertEqual(test_plan.select(["README.md", "boss.png"]), ["p0"])
        self.assertEqual(test_plan.select(["a.png", "player.gd"]), ["p1"])
        self.assertEqual(test_plan.select(["combat/aim.gd"]), ["p1", "--combat"])
        self.assertEqual(test_plan.select(["a.md"], combat=True), ["p1", "--combat"])
        self.assertEqual(test_plan.select([], full=True), ["all"])
        for paths in ([], ["../outside"], ["/outside"]):
            with self.assertRaises(ValueError):
                test_plan.select(paths)

    def test_git_selection(self):
        results = [b"\n", b"boss.gd\0", b"a b.md\0", b"boss.gd\0new.png\0"]
        with patch("test_plan.subprocess.run", side_effect=[
                subprocess.CompletedProcess([], 0, output) for output in results]):
            self.assertEqual(test_plan.changed(), ["a b.md", "boss.gd", "new.png"])

    def test_runner_is_explicit_and_propagates_failure(self):
        args = SimpleNamespace(paths=["combat/aim.gd"], all=False, combat=False, runner=None)
        with patch("test_plan.subprocess.run", return_value=subprocess.CompletedProcess([], 7)) as run:
            test_plan.plan(args)
            run.assert_not_called()
            args.runner = Path("runner")
            args.runner.touch()
            with self.assertRaises(SystemExit) as result:
                test_plan.plan(args)
            self.assertEqual(result.exception.code, 7)
            run.assert_called_once_with([str(args.runner.resolve()), "p1", "--combat"])
            args.runner = Path("link")
            args.runner.symlink_to("runner")
            with self.assertRaises(ValueError):
                test_plan.plan(args)
