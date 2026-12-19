import hashlib
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import content_review


class ContentReviewTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name).resolve()
        self.root = self.base / "docs/game"
        self.root.mkdir(parents=True)
        self.config = {"exports": ["data/menu.json", "data/systems.json"],
                       "entries": ["intro"], "expected": ["menu"],
                       "locales": {"en": "data/en.json"}, "asset_roots": ["images"]}
        self.rows = [{"id": "intro", "kind": "scene", "next": ["menu"]},
                     {"id": "menu", "kind": "scene", "name": "<button>",
                      "next": ["intro"], "refs": ["save"], "keys": ["continue"],
                      "assets": ["images/slot.png"]}]
        self.write("data/menu.json", self.rows)
        self.write("data/systems.json", [{"id": "save", "kind": "system"}])
        self.write("data/en.json", {"continue": "Continue"})
        self.write("images/slot.png", b"fixture")

    def write(self, name, data):
        path = self.base / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data if isinstance(data, bytes) else json.dumps(data).encode())

    def review(self):
        self.write("docs/game/content.json", self.config)
        return content_review.inspect(self.root)

    def test_unconfigured(self):
        result = content_review.inspect(self.root)
        self.assertFalse(result.configured)
        self.assertEqual(result.problems, [])
        self.assertEqual(result.digest, "")
        self.assertIn('id="content-review"', result.html)

    def test_cycles_allowed_and_unused_advisory(self):
        before = self.review().digest
        self.write("images/extras/unused.png", b"extra")
        result = self.review()
        self.assertEqual(result.digest, before)
        self.assertTrue(result.configured)
        self.assertEqual(result.problems, [])
        self.assertIn("images/extras/unused.png", result.html)
        self.assertIn("Used by · menu", result.html)
        self.assertIn("Game Systems</h3>save", result.html)
        self.assertIn("&lt;button&gt;", result.html)
        self.assertNotIn("<button>", result.html)
        self.assertNotIn(str(self.base), result.html)

    def test_changes_in_each_input_change_identity(self):
        self.write("game.csv", b"data")
        self.config["sources"] = {"game.csv": hashlib.sha256(b"data").hexdigest()}
        result = self.review()
        self.assertEqual(result.problems, [])
        self.assertEqual(result.digest, self.review().digest)
        for path, data in (("images/slot.png", b"new"), ("data/en.json", {"continue": "Go"}),
                           ("data/systems.json", [{"id": "save", "kind": "system", "cost": 5}]),
                           ("game.csv", b"changed")):
            self.write(path, data)
            changed = self.review()
            self.assertNotEqual(result.digest, changed.digest, path)
            result = changed
        self.assertIn("Source changed since export", result.html)

    def test_multiple_failures_together(self):
        self.config["expected"].append("chapter.2")
        self.rows += [{"id": "isolated", "kind": "scene", "next": []},
                      {"id": "save", "kind": "system", "refs": ["<missing>"]}]
        self.write("data/menu.json", self.rows)
        self.write("images/slot.png", b"")
        self.write("data/en.json", {"continue": " "})
        result = self.review()
        for issue in ("Expected ID absent", "Unreachable route", "Missing translation",
                      "Duplicate ID", "Missing dependency", "Missing, empty or unsafe asset"):
            self.assertIn(issue, " ".join(result.problems))
        self.assertNotIn("<missing>", result.html)

    def test_entry_contract(self):
        self.config["entries"] = []
        self.assertIn("Set entry IDs", self.review().html)
        self.config["entries"] = ["unknown"]
        self.assertIn("Unknown entry", self.review().html)

    def test_locales_and_minimal_export(self):
        self.config.pop("locales")
        self.assertIn("Set locale files", self.review().html)
        self.config = {"exports": ["data/systems.json"]}
        self.assertEqual(self.review().problems, [])

    def test_invalid_inputs_fail_closed(self):
        for value in ([{"id": "a"}], [{"kind": "item", "id": "a", "refs": "abc"}],
                      b'{"one":1,"one":2}', b'[NaN]', b'[', b'\xff'):
            self.write("data/menu.json", value)
            self.assertTrue(self.review().problems)
        for bad_config in (None, {}, {"exports": []}, {"exports": "bad"},
                           {"exports": ["data/missing.json"]}, {"command": "export"}):
            self.config = bad_config
            self.assertTrue(self.review().problems)

    def test_untrusted_paths(self):
        (self.base / "redirect").symlink_to(self.base / "data", target_is_directory=True)
        for path in ("../menu.json", "/home/menu.json", "C:/menu.json", ".hidden/menu.json",
                     "https://example.org/content", "redirect/menu.json"):
            self.config = {"exports": [path]}
            self.assertIn("path", self.review().problems[0].lower(), path)
        (self.base / "images/link").symlink_to(self.base / "game.csv")
        self.config = {"exports": ["data/systems.json"], "asset_roots": ["images"]}
        self.assertIn("Symlink", self.review().problems[0])


if __name__ == "__main__":
    unittest.main()
