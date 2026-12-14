import unittest
from pathlib import Path
import skill_routes as routes


class Routes(unittest.TestCase):
    def test_inventory(self):
        self.assertEqual(len(routes.CATALOG), 79)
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
