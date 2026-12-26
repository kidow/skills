"""Exercise the same Maps, Asset Library, Algorithms and checklist paths as dashboard refresh."""
import copy
import json
import unittest

import dashboard
import game_checks
import map_review
import test_maps


class LDtk(unittest.TestCase):
    def setUp(self):
        test_maps.Maps.setUp(self)
        self.item.pop("tmj")
        self.item.update(editor="LDtk 1.5.3", source="world.ldtk", level_iid="room")
        self.choice = dict(editor=self.item["editor"], representative="inn", reason="Rooms linked by doors",
                           iteration="Moved door in 21 seconds", integration="Reimport retained door target")
        self.manifest = dict(editor_selection=self.choice, maps=[self.item])
        self.ref = dict(entityIid="start", levelIid="room", layerIid="spawns", worldIid="world")
        self.scene["objects"][0].update(entity="Start", fields={})
        self.scene["objects"][1].update(entity="Door", fields={"to":dict(self.ref)})
        self.scene.update(auto_preview="Paint", tiles=1, ldtk=dict(level_iid="room", layers={
            "Wall":dict(grid=[3,1,100,0,0], cells=[0,1,0], auto=[[100,0,0,1]]),
            "Actors":dict(grid=[3,1,100,10,0])}))
        self.scene["layers"]["Paint"] = "tiles.png"
        common = dict(__cWid=3, __cHei=1, __gridSize=100, __pxTotalOffsetY=0,
                      gridTiles=[], autoLayerTiles=[], entityInstances=[])
        self.wall = dict(common, __identifier="Wall", layerDefUid=1, __type="IntGrid", iid="solid",
                         intGridCsv=[0,1,0], __tilesetDefUid=5, __pxTotalOffsetX=0,
                         autoLayerTiles=[dict(px=[100,0],t=0,f=1)])
        self.actors = dict(common, __identifier="Actors", layerDefUid=2, __type="Entities", iid="spawns",
                           __pxTotalOffsetX=10, entityInstances=[
            dict(iid="start", __identifier="Start", defUid=3, px=[40,50], fieldInstances=[]),
            dict(iid="door", __identifier="Door", defUid=4, px=[240,50], fieldInstances=[
                dict(__identifier="to", __type="EntityRef", __value=self.ref)])])
        self.level = dict(iid="room", identifier="Inn", pxWid=300, pxHei=100,
                          layerInstances=[self.wall,self.actors])
        self.project = dict(jsonVersion="1.5.3", levels=[self.level], defs=dict(
            tilesets=[dict(uid=5,relPath="tiles.png",__cWid=1,__cHei=1)],
            layers=[dict(uid=1, identifier="Wall", __type="IntGrid",
                         intGridValues=[dict(value=1,identifier="Grass",color="#00ff00")]),
                    dict(uid=2,identifier="Actors",__type="Entities")],
            entities=[dict(uid=3,identifier="Start",fieldDefs=[]),
                      dict(uid=4,identifier="Door",fieldDefs=[dict(identifier="to",canBeNull=False)])]))

    def rows(self):
        (self.root/"maps.json").write_text(json.dumps(self.manifest))
        (self.base/"world.ldtk").write_text(json.dumps(self.project))
        (self.base/"out.json").write_text(json.dumps(self.scene))
        return map_review.inspect(self.root)

    def approve(self):
        row = self.rows()[0]
        self.assertIn("stamp",row,row["note"])
        self.item["reviewed"] = row["stamp"]

    def test_pages_and_release_checks(self):
        self.approve()
        self.assertEqual([r["status"] for r in self.rows()], ["Verified","Verified"])
        dashboard.generate(self.root)
        for page, labels in {"maps":["Editor selection","IntGrid · Wall","Grass","Auto paint","Source entity links"],
                             "asset-library":["LDtk · Wall","maps.html#map-inn"],
                             "algorithms":["LDtk · Inn","IntGrid · Wall","Reached exit"]}.items():
            html = (self.root/(page+".html")).read_text()
            for label in labels:
                self.assertIn(label,html)
        self.scene["ldtk"]["layers"]["Wall"]["cells"][0] = 1
        self.assertIn("cells differ",self.rows()[0]["note"])
        checks = {r[1]:r[3] for r in game_checks.inventory(self.root)}
        self.assertEqual(checks["map.inn"],"Missing")
        self.assertEqual(checks["map.editor.selection"],"Needs verification")

    def test_external_and_scope(self):
        self.project.update(levels=[], worlds=[dict(levels=[dict(self.level, layerInstances=None,
                            externalRelPath="room.ldtkl")])])
        self.assertEqual(self.rows()[0]["status"],"Missing")
        file = self.base/"room.ldtkl"
        file.write_text(json.dumps(self.level))
        self.approve()
        self.project["worlds"][0]["levels"].append(dict(iid="other",identifier="New"))
        self.assertEqual(self.rows()[0]["status"],"Verified")
        file.write_text(json.dumps(dict(self.level,worldX=20)))
        self.assertEqual(self.rows()[0]["status"],"Needs verification")
        self.project["worlds"][0]["levels"][0]["externalRelPath"]="../escape.ldtkl"
        self.assertEqual(self.rows()[0]["status"],"Missing")

    def test_drift_and_corruption(self):
        cases = [(self.scene["objects"][1],"x",230), (self.scene["objects"][0],"entity","Enemy"),
                 (self.scene["objects"][1],"fields",{}), (self.ref,"entityIid","gone"),
                 (self.wall,"intGridCsv",[2,2,2]), (self.wall,"intGridCsv",[0,0]),
                 (self.wall["autoLayerTiles"][0],"t",3), (self.wall["autoLayerTiles"][0],"f",2),
                 (self.actors["entityInstances"][1],"fieldInstances",[]),
                 (self.actors["entityInstances"][0],"iid","door"), (self.item,"assets",[]),
                 (self.scene,"auto_preview","missing"), (self.level,"layerInstances",[None]),
                 (self.project,"jsonVersion","0.7"), (self.item,"level_iid","unknown")]
        for target,key,value in cases:
            with self.subTest(field=key,value=value):
                old = target[key]
                target[key] = value
                self.assertEqual(self.rows()[0]["status"],"Missing")
                target[key] = old

    def test_selection_and_legacy(self):
        self.approve()
        self.choice["uncertainty"] = "Door import costs"
        self.assertEqual(self.rows()[1]["status"],"Missing")
        self.choice["comparison"] = "Second trial needed 4 manual repairs vs zero"
        self.assertEqual(self.rows()[1]["status"],"Verified")
        del self.manifest["editor_selection"]
        self.assertEqual(len(self.rows()),1)
        self.assertEqual(self.rows()[0]["status"],"Verified")

    def test_one_bad_room(self):
        self.approve()
        other = copy.deepcopy(self.level)
        other.update(iid="other",identifier="Cellar",layerInstances=[other["layerInstances"][0]])
        self.project["levels"].append(other)
        self.manifest["maps"].append(dict(self.item,id="cellar",level_iid="other",export="cellar.json"))
        scene = dict(self.scene,id="cellar",objects=[],imported_ids=[],walk=None,
                     ldtk=dict(level_iid="other",layers={}))
        (self.base/"cellar.json").write_text(json.dumps(scene))
        self.assertEqual([r["status"] for r in self.rows()],["Verified","Missing","Verified"])

    def test_bad_ref_stays_local_and_dashboard_escapes_labels(self):
        self.level["identifier"] = "<script>Bad()</script>"
        self.approve()
        dashboard.generate(self.root)
        html = (self.root/"maps.html").read_text()
        self.assertNotIn("<script>Bad()",html)
        self.assertIn("&lt;script&gt;Bad()",html)
        self.ref["entityIid"] = []
        self.rows()
        dashboard.generate(self.root)
        self.assertIn("Invalid LDtk reference",(self.root/"maps.html").read_text())

    def test_cross_room_reference_and_return(self):
        other = copy.deepcopy(self.level)
        other.update(iid="other", identifier="Cellar")
        actors = other["layerInstances"][1]
        actors["iid"] = "cellar-actors"
        actors["entityInstances"] = [dict(actors["entityInstances"][0],iid="arrival")]
        self.project["levels"].append(other)
        self.ref.update(levelIid="other",layerIid="cellar-actors",entityIid="arrival")
        self.scene["objects"][1].update(target="cellar",arrival="arrival",fields={"to":dict(self.ref)})
        self.manifest["maps"].append(dict(self.item,id="cellar",level_iid="other",export="cellar.json"))
        scene = copy.deepcopy(self.scene)
        scene["ldtk"]["level_iid"] = "other"
        scene.update(id="cellar",objects=[dict(scene["objects"][0],id="arrival")],imported_ids=["arrival"])
        (self.base/"cellar.json").write_text(json.dumps(scene))
        self.approve()
        self.assertEqual(self.rows()[0]["status"],"Verified")
        self.scene["objects"][1].update(target="inn",arrival="start")
        self.assertIn("portal reference differs",self.rows()[0]["note"])
