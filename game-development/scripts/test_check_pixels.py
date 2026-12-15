import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest

import check_pixels as checker

try:
    from PIL import Image
except ImportError:
    Image = None


class PixelChecks(unittest.TestCase):
    def setUp(self):
        self.data = dict(cell=[1, 1], layout=[2, 1], block=2,
                         palette=["#ff0000"], alpha=[0, 255])
        self.rules = checker.profile(self.data)

    def test_sample(self):
        path = Path(__file__).resolve().parents[1] / "references/pixel-art/sample-profile.json"
        self.assertEqual(checker.profile(json.loads(path.read_text()))[0], (128, 32))

    def test_invalid_profile(self):
        for key, value in dict(block=True, cell=[1, 0], palette=["red"],
                               layout=[1], alpha=[256]).items():
            with self.assertRaises(ValueError):
                checker.profile({**self.data, key: value})

    @unittest.skipUnless(Image, "Pillow required")
    def test_visibility_and_block(self):
        image = Image.new("RGBA", (4, 2))
        image.putpixel((1, 1), (10, 200, 10, 0))
        self.assertEqual(checker.inspect(image, self.rules), {})
        image.putpixel((3, 0), (1, 2, 3, 128))
        issues = checker.inspect(image, self.rules)
        self.assertEqual(set(issues), {"alpha", "palette", "block"})
        for issue in issues.values():
            self.assertEqual(issue["first"], [3, 0])
            self.assertEqual(issue["count"], 1)

    @unittest.skipUnless(Image, "Pillow required")
    def test_png_batch(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            root = Path(tmp)
            spec, good, bad = root / "p.json", root / "ok.png", root / "bad.png"
            spec.write_text(json.dumps(self.data))
            Image.new("RGB", (4, 2), "red").save(good)
            Image.new("RGB", (2, 2), "red").save(bad)
            self.assertEqual(checker.main([str(spec), str(good)]), 0)
            self.assertEqual(checker.main([str(spec), str(bad), str(good)]), 1)
            self.assertEqual(checker.main([str(spec), str(spec), str(bad)]), 2)
