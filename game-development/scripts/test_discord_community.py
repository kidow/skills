import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import dashboard
import discord_community as community
import game
import game_checks


class DiscordTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / "docs/game"
        self.root.mkdir(parents=True)
        (self.root / "progress.md").write_text("- Genre: puzzle")
        self.path = self.root / "discord.json"
        self.record = dict(phase="planning", plan="v1",
                           checks={"plan": dict(plan="v1", status="Verified", evidence="brief-1")},
                           approvals={"private": dict(plan="v1", decision="approval-1", scope="setup-1")})

    def save(self):
        self.path.write_text(json.dumps(self.record))
        return community.load(self.root)

    def test_pending_game_blocks_even_with_record(self):
        self.save()
        with self.assertRaisesRegex(ValueError, "unresolved"):
            community.require(self.root, "private", "setup-1")
        dashboard.generate(self.root)
        page = (self.root / "dashboard.html").read_text()
        self.assertIn('href="#discord"', page)
        self.assertIn("Locked", page)
        self.assertNotIn("Recorded, verify before acting", page)

    def test_independent_approval_and_scope(self):
        data = self.save()
        self.assertEqual(community.block(data, "private", "setup-1"), "")
        self.assertTrue(community.block(data, "private", "other"))
        data["phase"] = "private"
        for k in community.TASKS:
            data["checks"][k] = dict(plan="v1", status="Verified", evidence="test")
        for action in ("public", "post", "integration", "invite"):
            self.assertIn("approval", community.block(data, action, "setup-1"))
        data["approvals"]["invite"] = dict(plan="v1", decision="owner-2", scope="testers")
        self.assertFalse(community.block(data, "invite", "testers"))
        data["approvals"]["invite"]["used"] = True
        self.assertTrue(community.block(data, "invite", "testers"))
        data["phase"] = "planning"
        data["plan"] = "v2"
        self.assertTrue(community.block(data, "private", "setup-1"))

    def test_local_only_and_optional(self):
        old = list(game_checks.inventory(self.root))
        self.record["metrics"] = {"bugs": 3, "feedback": 2}
        self.record["private"] = "DO-NOT-RENDER"
        self.save()
        verified = {"sprite": {"status": "Verified"}}
        page = community.panel(self.root, False, verified, 0)
        self.assertIn("Open bugs 3", page)
        self.assertNotIn("DO-NOT-RENDER", page)
        self.assertIn("Locked", community.panel(self.root, True, verified, 0))
        self.assertIn("Locked", community.panel(self.root, False, {}, 0))
        self.assertIn("Locked", community.panel(self.root, False, {"a":{"status":"Pending"}}, 0))
        self.record["metrics"]["bugs"] = -1
        self.path.write_text(json.dumps(self.record))
        self.assertIn("Locked", community.panel(self.root, False, verified, 0))
        self.assertEqual(list(game_checks.inventory(self.root)), old)

    def test_cli_rechecks_asset_status(self):
        with patch("sys.argv", ["game.py", "discord-check", "private", "setup-1"]), \
                patch.object(game, "ROOT", self.root), patch.object(game, "check"), \
                patch.object(game, "review_sync", side_effect=game.PendingReview("stale")), \
                patch.object(community, "require") as gate:
            with self.assertRaisesRegex(game.PendingReview, "stale"):
                game.main()
            gate.assert_not_called()

    def test_exclusions_and_unverified_checks(self):
        self.record["phase"] = "excluded"
        self.assertTrue(community.block(self.save(), "private", "setup-1"))
        self.record["phase"] = "planning"
        self.record["checks"]["plan"]["status"] = "N/A"
        self.assertTrue(community.block(self.save(), "private", "setup-1"))
        self.record["checks"]["plan"] = {"status":"Verified", "plan":"v1"}
        self.assertTrue(community.block(self.save(), "private", "setup-1"))
