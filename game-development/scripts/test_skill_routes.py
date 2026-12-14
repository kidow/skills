import unittest
from pathlib import Path
import skill_routes as routes


class Routes(unittest.TestCase):
    def test_inventory(self):
        self.assertEqual(len(routes.CATALOG), 89)
        self.assertEqual(list(routes.SOURCE.values()).count("base"), 79)
        self.assertEqual(len(routes.ENGINES), 12)
        for group, entries in routes.GROUPS.items():
            for name in set(entries.values()):
                self.assertEqual(routes.candidates(group, [name]), [name])

    def test_priority(self):
        self.assertEqual(routes.candidates('godot', ['movement', 'platformer']),
                         ['godot-2d-movement', 'platformer'])
        self.assertEqual(routes.candidates('unity', ['inventory','inventory','saves','rpg','docs']),
                         ['unity-scriptableobjects','save-systems','rpg'])
        self.assertEqual(routes.candidates(None, ['movement','platformer']), ['platformer'])
        self.assertEqual(routes.verified(None, routes.CATALOG), {})
        self.assertEqual(routes.verified(Path(__file__).parent, routes.CATALOG), {})

    def test_specialists(self):
        from unittest.mock import patch
        names = routes.candidates("unity", ["sprites", "atlas", "balance", "readability"])
        self.assertEqual(names, ["manage-sprite-atlas", "sprite-pipeline", "evaluating-gameplay-balance"])
        self.assertEqual(routes.candidates("unity", ["synth", "matter", "migration-v4"]), [])
        with patch.dict(routes.os.environ, {}, clear=True):
            self.assertEqual(routes.resolve_docs(None, names), {})

    def test_blob(self):
        from tempfile import TemporaryDirectory
        from unittest.mock import patch
        name = "sprite-pipeline"
        rel = routes.CATALOG[name]
        with TemporaryDirectory() as tmp:
            root = Path(tmp).resolve()
            path = root / rel
            path.parent.mkdir(parents=True)
            path.write_bytes(b"ok")
            blob = routes.hashlib.sha1(b"blob 2\0ok").hexdigest()
            pin = routes.PROVIDERS["studio"][0]
            def check(head):
                replies = [str(root).encode(), head.encode(), f"100644 blob {blob}\t{rel}".encode()]
                with patch.object(routes.subprocess, "check_output", side_effect=replies):
                    return routes.verified(root, [name], "studio")
            self.assertEqual(check(pin), {name: str(path)})
            self.assertEqual(check(routes.PIN), {})
            path.write_bytes(b"changed")
            self.assertEqual(check(pin), {})

    def test_detection(self):
        from unittest.mock import Mock
        root = Mock()
        root.glob.side_effect = lambda pattern: [Mock()] if pattern in ('project.godot','*.uproject') else []
        from unittest.mock import MagicMock
        folder = MagicMock()
        folder.glob = root.glob
        folder.__truediv__.return_value.is_file.return_value = False
        self.assertEqual(set(routes.detect(folder)), {'godot','unreal'})


if __name__ == '__main__':
    unittest.main()
