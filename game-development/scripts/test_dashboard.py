import unittest
from unittest.mock import patch
from pathlib import Path

from dashboard import generate, render, library, gallery, preview


class DashboardTests(unittest.TestCase):
    def test_version_uses_project_record(self):
        self.assertIn("Game version · 0.2.1", render("- Version: 0.2.1", {}))
        self.assertIn("Game version · Not recorded", render("", {}))

    def test_launch_targets(self):
        html = render("- Play: http://localhost:8000/play/\n- Debug: http://127.0.0.1:8001/", {})
        self.assertEqual(html.count('target="_blank"'), 2)
        for entry in ("javascript:alert(1)", "https://localhost.example.com", "https://localhost@remote",
                      "http://localhost:invalid", "Open editor <Test>"):
            self.assertNotIn('target="_blank"', render("- Debug: " + entry, {}))
        duplicate = render("- Play: http://localhost/\n- Debug: http://localhost/", {})
        self.assertIn("separate development entry", duplicate)
        self.assertEqual(duplicate.count('target="_blank"'), 1)

    def test_gallery_pairs_media_and_escapes_labels(self):
        root = Path("docs/game")
        row = {"status": "Pending", "snapshot": {"family": "A&B",
               "references": {"refs/idle.gif": "hash"}}, "proof": {"loop.webm": "hash"}}
        with patch.object(Path, "is_file", return_value=True), patch.object(
                Path, "stat", return_value=type("Stat", (), {"st_size": 10})):
            content = gallery(root, {"idle 1.png": row, "sound.wav": row})
        for value in ("A&amp;B", "Pending", "refs/idle.gif", "idle%201.png",
                      "<audio controls", "<video controls"):
            self.assertIn(value, content)
        self.assertNotIn("autoplay", content)

    def test_invalid_media_paths(self):
        for path in ("../private.png", "/outside.wav", "missing-file.webm", "bad.html"):
            self.assertNotIn("src=", preview(Path("docs/game"), path))

    def test_document_categories_and_safe_content(self):
        root = Path(__file__).resolve().parents[1] / "references"
        with patch.object(Path, "read_text", return_value="# Title\n<script>bad()</script>"):
            html = library(root)
        self.assertIn("narrative (", html)
        self.assertIn('href="narrative/index.md"', html)
        self.assertIn("&lt;script&gt;", html)
        self.assertNotIn("<script>", html)

    def test_external_path_rejected(self):
        with patch.object(Path, "exists", return_value=True), patch.object(
                Path, "read_text", return_value='{"Design":["../outside.md"]}'):
            with self.assertRaises(ValueError):
                library(Path("docs/game"))

    def test_stage_transition_keeps_roadmap_and_filters_tasks(self):
        body = ("- Milestone: A | Prototype | Try | Playtest\n"
                "- Milestone: B | Beta | Verify | QA\n"
                "- Task: A | Done | First run | Recorded\n"
                "- Task: B | Open | Test <save> | Reload\n- Active: ")
        first, second = render(body + "A", {}), render(body + "B", {})
        self.assertIn("First run", first)
        self.assertNotIn("First run", second)
        self.assertIn("Prototype", second)
        self.assertIn("Test &lt;save&gt;", second)
        with self.assertRaises(ValueError):
            render(body + "C", {})

    def test_missing_records_are_unknown(self):
        html = render("- Stage: Prototype", {})
        self.assertIn("Stage · Prototype", html)
        self.assertIn("Not recorded", html)
        self.assertNotIn("<progress ", html)

    def test_review_totals_and_untrusted_text(self):
        html = render("- Feature: Menu | 2/3 | Testing\n- Bug: <script>alert(1)</script>",
                      {"A&B": {"status": "Verified"}, "b": {"status": "Pending"}})
        for value in ("2/3 · 67%", "1/2 · 50%", "Pending (1)", "A&amp;B", "&lt;script&gt;"):
            self.assertIn(value, html)
        self.assertNotIn("<script>", html)

    def test_rejects_impossible_counts(self):
        with self.assertRaises(ValueError):
            render("- Feature: Menu | 3/2 | Testing", {})

    def test_preserves_other_dashboard(self):
        with patch.object(Path, "exists", return_value=True), patch.object(
                Path, "read_text", return_value="User content"):
            with self.assertRaisesRegex(ValueError, "Preserved"):
                generate(Path("docs/game"))
