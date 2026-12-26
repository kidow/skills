import base64
import json
from pathlib import Path
import tempfile
import unittest

import dashboard
import game_checks
import map_review


class Maps(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.base = Path(tmp.name)
        self.root = self.base / "docs/game"
        self.root.mkdir(parents=True)
        (self.root/"progress.md").write_text("- Version: v1")
        (self.base/"tiles.png").write_bytes(base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mNk+A8AAQUBAScY42YAAAAASUVORK5CYII="))
        (self.root/"asset-library.json").write_text('[{"category":"Environments","source":"tiles.png","name":"Forest"}]')
        (self.root/"algorithms.json").write_text('{"systems":[{"id":"route"}]}')
        self.item = dict(id="inn", source="inn.tmj", tmj="inn.tmj", export="out.json",
                         editor="Tiled", revision="r1", approval="Owner approved inn r1", kind="authored",
                         assets=["tiles.png"],algorithms=["route"])
        self.scene = dict(id="inn", build="v1", width=300, height=100, layers={"Floor":"tiles.png"},
                          objects=[dict(id="start",kind="spawn",x=50,y=50),
                                   dict(id="door",kind="portal",x=250,y=50,required=True,target="inn",arrival="start")],
                          imported_ids=["start","door"], walk=["..."], tiles=2, tiles_valid=True,
                          collision="Checked walls", zones="Camera stays inside", routes="Reached exit",
                          play="Round trip in editor", performance="GPU 4ms", passed=True)
        self.cells = [1,0,0x80000001]
        self.tile = dict(type="map", tilesets=[dict(firstgid=1,tilecount=1,image="tiles.png")],
                         layers=[dict(type="tilelayer",width=3,height=1,data=self.cells)])

    def inspect(self):
        (self.root/"maps.json").write_text(json.dumps(dict(maps=[self.item])))
        (self.base/"out.json").write_text(json.dumps(self.scene))
        (self.base/"inn.tmj").write_text(json.dumps(self.tile))
        return map_review.inspect(self.root)[0]

    def test_links_and_drift(self):
        self.item["reviewed"] = self.inspect()["stamp"]
        self.assertEqual(self.inspect()["status"], "Verified")
        dashboard.generate(self.root)
        for page in ("asset-library","algorithms"):
            self.assertIn("maps.html#map-inn", (self.root/(page+".html")).read_text())
        html = (self.root/"maps.html").read_text()
        for part in ("asset-library.html#asset-", "algorithms.html#alg.route", "Floor", "door", "2 tiles"):
            self.assertIn(part,html)
        self.scene["objects"][0]["x"] = 60
        self.assertEqual(self.inspect()["status"], "Needs verification")
        self.assertEqual(next(r[3] for r in game_checks.inventory(self.root) if r[1]=="map.inn"),"Needs verification")

    def test_validation(self):
        for grid in ("#..",".#.","..#"):
            self.scene["walk"]=[grid]
            self.assertEqual(self.inspect()["status"],"Missing")
        self.scene["walk"]=["..."]
        self.scene["objects"][1]["arrival"]="gone"
        self.assertIn("portal",self.inspect()["note"])
        self.scene["objects"][1]["arrival"]="start"
        self.scene["imported_ids"].pop()
        self.assertIn("imported",self.inspect()["note"])
        self.cells[0]=2
        self.assertIn("GID",self.inspect()["note"])
        self.item["source"]="../outside"
        self.assertIn("Missing project file",self.inspect()["note"])

    def test_scope_and_seeds(self):
        self.assertEqual(map_review.inspect(self.root)[0]["status"],"Missing")
        (self.root/"maps.json").write_text('{"excluded":"Menu-only puzzle"}')
        self.assertEqual(map_review.inspect(self.root)[0]["status"],"N/A")
        self.item["kind"]="generated"
        self.assertIn("seed",self.inspect()["note"])
        self.scene.update(seeds=["1","2","3","4"], replay="Matched all exports")
        self.assertIn("stamp",self.inspect())
