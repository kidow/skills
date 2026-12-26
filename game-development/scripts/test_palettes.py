import contextlib
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import asset_library
import dashboard
import game_checks
import lospec_palette
import map_review
import palette_review
import shader_lab
import test_maps

try:
    from PIL import Image
except ImportError:
    Image = None


class PaletteTools(unittest.TestCase):
    def test_api_and_offline(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory)/"input.json"
            target = Path(directory)/"copy.json"
            raw = dict(name="Original",author="Studio",colors=["ff00ff","000000","ff00ff"])
            source.write_text(json.dumps(raw))
            with contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()):
                with patch("lospec_palette.build_opener",side_effect=AssertionError):
                    lospec_palette.main(["example",str(target),"--input",str(source)])
                self.assertEqual(json.loads(target.read_text())["colors"], ["#FF00FF","#000000","#FF00FF"])
                with self.assertRaises(SystemExit):
                    lospec_palette.main(["example",str(target)])
                with patch("lospec_palette.build_opener") as opener:
                    opener.return_value.open.return_value = io.BytesIO(source.read_bytes())
                    lospec_palette.main(["example",str(Path(directory)/"online.json")])
                    opener.return_value.open.assert_called_once_with(
                        "https://lospec.com/palette-list/example.json",timeout=10)
            self.assertEqual(json.loads(source.read_text()),raw)
        for invalid in ("../a","https://other","bad?x=y"):
            with self.assertRaises(ValueError):
                lospec_palette.url(invalid)

    def test_activation(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            for style, active in (("Watercolor",False),("Pixel art",True),("Pixel-art",True),("Limited palette",True)):
                (root/"progress.md").write_text("- Art style: " + style)
                self.assertEqual(bool(palette_review.inspect(root,[],[]).checks),active)
            (root/"palettes.json").write_text("[]")
            self.assertEqual(palette_review.inspect(root,[],[]).checks[0][3],"Missing")

    def test_contrast(self):
        self.assertAlmostEqual(palette_review.contrast("#FFCD75","#A7F070"),1.08,places=2)
        self.assertEqual(palette_review.contrast("#000000","#FFFFFF"),21)


@unittest.skipIf(Image is None,"Pillow not installed")
class PaletteProject(unittest.TestCase):
    def setUp(self):
        test_maps.Maps.setUp(self)
        self.item["palette"] = "forest"
        self.scene["palette_observed"] = "Readable at dusk"
        test_maps.Maps.inspect(self)
        choices = []
        for i,ident in enumerate(("night","day","mist","sun")):
            snapshot = dict(name="Navy <scene>",author="Studio",colors=["#000000","#FFFFFF","#00FF00"])
            (self.base/(ident+".json")).write_text(json.dumps(snapshot))
            Image.new("RGB",(4,4),(i*50,0,0)).save(self.base/(ident+".png"))
            choices.append(dict(id=ident,file=ident+".json",scene=ident+".png"))
        self.data = dict(choices=choices,selected="night",research="Compared Lospec ramps with studio colors",
            roles=dict(sky=["#000000","#FFFFFF"],leaves=["#000000","#00FF00"]),
            families=dict(base=dict(roles=["sky"]),forest=dict(roles=["leaves"],variant_of="base",
                          review="Played the forest in grayscale")),rights="Originals by studio",
            approval="Owner selected Night",contrast=[dict(use="Prompt",foreground="#FFFFFF",background="#000000",
                minimum=4.5,cue="Outline and text",observed="Readable on handheld")])
        self.sheet = self.base/"tiles.png"
        image = Image.new("RGBA",(3,1))
        image.putdata([(0,255,0,255),(0,0,0,255),(255,0,255,0)])
        image.save(self.sheet)
        (self.base/"glow.frag").write_text("// sample")
        effect = dict.fromkeys(shader_lab.FIELDS,"Playtest result")
        effect.update(mode="runtime",authoring="original",before="night.png",after="sun.png",
                      palette_observed="Preserved text during glow",passed=True)
        self.entries = [dict(name="Forest",category="Environments",source="tiles.png",palette="forest"),
                        dict(name="Glow",category="Shaders",source="glow.frag",shader=effect)]

    def report(self, stale=False):
        (self.root/"asset-library.json").write_text(json.dumps(self.entries))
        (self.root/"palettes.json").write_text(json.dumps(self.data))
        library = list(asset_library.load(self.root))
        return palette_review.inspect(self.root,library,map_review.inspect(self.root,library=library),stale)

    def approve(self):
        self.data["reviewed"] = self.report().stamp
        result = self.report()
        self.assertTrue(result.checks)
        self.assertTrue(all(row[3]=="Verified" for row in result.checks),result.checks)
        return result

    def test_dashboard(self):
        result = self.approve()
        self.assertEqual(len(result.assets["tiles.png"]["counts"]),2)
        with patch("lospec_palette.build_opener",side_effect=AssertionError):
            dashboard.generate(self.root)
        for page, fragment in (("design-system","Navy &lt;scene&gt;"),("asset-library","Visible colors"),
                               ("maps","Readable at dusk"),("accessibility","21.00:1"),("shader-lab","1 new colors"),
                               ("dashboard","palette.baseline")):
            self.assertIn(fragment,(self.root/(page+".html")).read_text())
        self.assertTrue(all(c[3]=="Needs verification" for c in self.report(True).checks))

    def test_mismatch_and_exception_scope(self):
        self.approve()
        Image.new("RGB",(2,1),"red").save(self.sheet)
        original = self.sheet.read_bytes()
        report = self.report()
        self.assertEqual(report.assets["tiles.png"]["first"],[0,0,"#FF0000"])
        checks = list(game_checks.inventory(self.root))
        self.assertTrue(any(c[1].startswith("palette.source.") and c[3]=="Missing" for c in checks))
        dashboard.generate(self.root)
        self.assertIn("Unapproved",(self.root/"asset-library.html").read_text())
        self.assertEqual(self.sheet.read_bytes(),original)
        self.entries[0]["palette_exception"] = dict(colors=["#FF0000"],reason="Approved exit",
            approval="Owner accepted this marker",sha256=palette_review.checksum(self.sheet),baseline=report.stamp)
        self.assertEqual(self.report().assets["tiles.png"]["status"],"Verified")
        Image.new("RGB",(3,1),"red").save(self.sheet)
        self.assertEqual(self.report().assets["tiles.png"]["status"],"Missing")

    def test_approval_and_legacy(self):
        self.approve()
        self.data["roles"]["sky"].reverse()
        self.assertEqual(self.report().checks[0][3],"Needs verification")
        self.data["choices"].pop()
        self.assertEqual(self.report().checks[0][3],"Missing")
        self.data.update(existing=True,prior_approval="Original owner art brief")
        self.approve()
        self.data["choices"][0]["scene"] = "../outside.png"
        self.assertEqual(self.report().checks[0][3],"Missing")

    def test_cues_alpha_and_shader(self):
        self.approve()
        self.data["contrast"][0].update(background="#00ff00")
        self.entries[1]["shader"].pop("palette_observed")
        Image.new("RGBA",(2,1),(0,255,0,90)).save(self.sheet)
        r = self.report()
        self.assertEqual(r.pairs[0][3],"Missing")
        self.assertEqual(r.assets["tiles.png"]["alpha"],2)
        self.assertEqual(r.effects["glow.frag"]["status"],"Missing")
        self.data["roles"]["sky"] = ["#aaaaaa"]
        self.assertEqual(self.report().checks[0][3],"Missing")

    def test_dependency_unavailable(self):
        with patch("check_pixels.scan", side_effect=ImportError):
            r = self.report()
        self.assertEqual(r.assets["tiles.png"]["status"],"Missing")
        self.assertIn("Pillow",r.assets["tiles.png"]["note"])

    def test_comparison_before_selection(self):
        self.data.pop("selected")
        for ident, url in (("night","https://lospec.com/palette-list/greyt-bit"),("sun","javascript:bad()")):
            path = self.base/(ident+".json")
            source = json.loads(path.read_text())
            source["url"] = url
            path.write_text(json.dumps(source))
        self.assertEqual(self.report().checks[0][3],"Missing")
        dashboard.generate(self.root)
        html = (self.root/"design-system.html").read_text()
        self.assertIn('href="https://lospec.com/palette-list/greyt-bit"',html)
        self.assertNotIn('href="javascript:',html)
        self.assertIn("Choose the palette",html)
