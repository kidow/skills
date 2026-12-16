import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

import project_hub as hub


class ProjectHubTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.home = self.base / "hub"
        self.project = self.base / "Game A #1"
        self.project.mkdir()
        self.root = self.project / "docs/game"
        self.index = self.home / "index.html"
        self.registry = self.home / "projects.json"
        self.snapshot = self.root / "dashboard.html"
        self.shortcut = self.project / "dashboard.html"
        env = patch.dict(os.environ, GAME_DEVELOPMENT_HOME=str(self.home))
        env.start()
        self.addCleanup(env.stop)

    def cli(self, *args, cwd=None, ok=True):
        result = subprocess.run([sys.executable, "-B", str(Path(__file__).with_name("game.py").resolve()), *args],
                                cwd=cwd or self.project, capture_output=True, text=True)
        self.assertEqual(result.returncode == 0, ok, result.stdout + result.stderr)
        return result

    def records(self):
        return json.loads(self.registry.read_text())["projects"]

    def test_multiple_projects(self):
        self.cli("init-project")
        self.assertFalse(self.home.exists())
        self.assertFalse(self.root.exists())
        self.cli("init-project", "--write")
        self.assertIn("docs/game/dashboard.html", self.shortcut.read_text())
        other = self.base / "B"
        other.mkdir()
        self.cli("init-project", "--write", cwd=other)
        (self.root / "progress.md").write_text("- Project: <Alpha>\n- Genre: RPG\n- Stage: Demo")
        self.cli("dashboard")
        self.assertEqual(len(self.records()), 2)
        html = self.index.read_text()
        self.assertIn(self.snapshot.as_uri(), html)
        self.assertIn("&lt;Alpha&gt;", html)
        self.assertIn("RPG · Demo", html)
        self.assertIn("Stage · Demo", self.snapshot.read_text())
        self.snapshot.unlink()
        self.cli("projects")
        self.assertIn("Unavailable", self.index.read_text())
        self.cli("projects", "--forget", str(self.project))
        self.assertEqual(list(self.records()), [str(other)])

    def test_persistent_privacy(self):
        self.cli("init-project", "--write", "--local-only")
        self.cli("dashboard")
        self.assertFalse(self.home.exists())
        self.cli("dashboard", "--register")
        self.assertIn(str(self.project), self.records())
        self.cli("dashboard", "--local-only")
        self.cli("dashboard")
        self.assertEqual(self.records(), {})
        self.assertNotIn(self.project.name, self.index.read_text())

    def test_conflicts_and_recovery(self):
        self.shortcut.write_text("custom")
        self.cli("init-project", "--write")
        self.assertEqual(self.shortcut.read_text(), "custom")
        last = self.snapshot.read_bytes()
        review = self.root / "review.json"
        review.write_text("{")
        self.cli("dashboard", ok=False)
        self.assertEqual(last, self.snapshot.read_bytes())
        self.assertIn("Refresh failed", self.index.read_text())
        review.unlink()
        self.cli("dashboard")
        self.assertNotIn("Refresh failed", self.index.read_text())
        self.registry.write_text("{}")
        self.cli("dashboard", ok=False)
        self.assertEqual(self.registry.read_text(), "{}")

    def test_reviews_and_git(self):
        subprocess.run(["git", "init", "-q"], cwd=self.project, check=True)
        self.cli("init-project", "--write")
        subprocess.run(["git", "check-ignore", "-q", "dashboard.html"], cwd=self.project, check=True)
        subprocess.run(["git", "check-ignore", "-q", "docs/game/dashboard.html"], cwd=self.project, check=True)
        (self.project / "ref.png").write_bytes(b"ref")
        (self.project / "art").mkdir()
        asset = self.project / "art/item.png"
        asset.write_bytes(b"sprite")
        record = {"families": {"Art": {"references": ["ref.png"], "sources": ["art"]}}}
        (self.root / "review.json").write_text(json.dumps(record))
        self.cli("dashboard")
        self.assertIn("Pending", self.snapshot.read_text())
        asset.unlink()
        self.cli("review-sync", "--write", ok=False)
        self.assertIn("Removed", self.snapshot.read_text())

    def test_local_open(self):
        self.cli("init-project", "--write")
        with patch.object(hub.webbrowser, "open", return_value=True) as browser:
            hub.launch(self.snapshot)
            browser.assert_called_once_with(self.snapshot.as_uri())

    def test_global_conflict_keeps_local_html(self):
        self.home.mkdir()
        self.index.write_text("personal page")
        self.cli("init-project", "--write", ok=False)
        self.assertTrue(self.snapshot.is_file())
        self.assertEqual(self.index.read_text(), "personal page")
        self.assertFalse(self.registry.exists())
