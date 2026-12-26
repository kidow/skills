"""Read a selected LDtk 1.5 level and compare it with independent engine evidence."""
import hashlib
import json
import os
from pathlib import Path

from evidence import local_file, meaningful


def check(condition, message):
    if not condition:
        raise ValueError(message)


def unique(rows, key):
    result = {}
    for row in rows:
        value = row[key]
        check(value not in result and (meaningful(value) or type(value) is int),
              "Duplicate or invalid LDtk " + key)
        result[value] = row
    return result


def relative(source, rel):
    check(meaningful(rel) and not Path(rel).is_absolute(), "Invalid LDtk relative path")
    return os.path.normpath(str(Path(source).parent / rel))


def load(root, path, cache):
    if path not in cache:
        file = local_file(root, path)
        check(file and file.stat().st_size <= 64000000, "Missing or oversized LDtk file: " + path)
        cache[path] = json.loads(file.read_bytes())
    return cache[path]


def read_level(root, item, attach, hashes, cache):
    source = item["source"]
    check(source.lower().endswith(".ldtk") and "tmj" not in item, "Use one LDtk project source")
    project = load(root, source, cache)
    check(project["jsonVersion"].startswith("1.5."), "Check LDtk schema version (expected 1.5.x)")
    worlds = project.get("worlds", [])
    levels = unique(project["levels"] + [level for world in worlds for level in world["levels"]], "iid")
    world_ids = {level["iid"]: world.get("iid") for world in worlds for level in world["levels"]}
    iid = item.get("level_iid")
    check(meaningful(iid) and iid in levels, "Select a valid LDtk level_iid")

    def resolve(key):
        check(meaningful(key) and key in levels, "Unknown LDtk level reference")
        header = levels[key]
        if not header.get("externalRelPath"):
            return header
        name = relative(source, header["externalRelPath"])
        check(name.endswith(".ldtkl"), "Expected an external .ldtkl level")
        body = load(root, name, cache)
        check(all(body[k] == header[k] for k in ("iid", "pxWid", "pxHei")), "External LDtk level mismatch")
        return body

    level = resolve(iid)
    check(isinstance(level["layerInstances"], list), "Missing LDtk layer instances")
    defs = project["defs"]
    layers = unique(defs["layers"], "uid")
    tilesets = unique(defs["tilesets"], "uid")
    types = unique(defs["entities"], "uid")
    used = {}
    result = dict(iid=iid, name=level["identifier"], width=level["pxWid"], height=level["pxHei"],
                  layers={}, entities={}, grids=[], assets={}, refs=[], tiles=0, auto=0)
    check(meaningful(result["name"]), "Invalid LDtk level name")
    instances = unique(level["layerInstances"], "__identifier")
    for name, layer in instances.items():
        check(meaningful(name), "Invalid LDtk layer name")
        definition = layers[layer["layerDefUid"]]
        used["layer:" + name] = definition
        kind = layer["__type"]
        check(kind in ("Tiles", "IntGrid", "AutoLayer", "Entities") and
              definition["identifier"] == name and definition["__type"] == kind, "LDtk layer mismatch: " + name)
        w, h, size = layer["__cWid"], layer["__cHei"], layer["__gridSize"]
        x, y = layer["__pxTotalOffsetX"], layer["__pxTotalOffsetY"]
        check(all(type(v) is int and v > 0 for v in (w,h,size)) and
              all(type(v) is int for v in (x,y)), "Invalid LDtk grid: " + name)
        report = {"grid": [w,h,size,x,y]}
        result["layers"][name] = report
        if kind == "IntGrid":
            values = layer["intGridCsv"]
            legend = unique(definition["intGridValues"], "value")
            check(isinstance(values, list) and len(values) == w*h <= 262144 and
                  all(type(v) is int and (v == 0 or v > 0 and v in legend) for v in values),
                  "Invalid LDtk IntGrid dimensions or value: " + name)
            report["cells"] = values
            result["grids"].append((name, report, legend))
        elif layer.get("intGridCsv"):
            raise ValueError("Unexpected IntGrid data: " + name)
        uid = layer.get("__tilesetDefUid")
        if uid is not None:
            sheet = tilesets[uid]
            used["tileset:" + str(uid)] = sheet
            rel = sheet.get("relPath")
            if rel:
                check(layer.get("__tilesetRelPath") in (None, rel), "LDtk tileset path mismatch: " + name)
                path = relative(source, rel)
                attach(path)
                result["assets"].setdefault(path, []).append(name)
        for field, label in (("gridTiles", "tiles"), ("autoLayerTiles", "auto")):
            if not layer[field]:
                continue
            check(uid is not None, "Missing LDtk tileset: " + name)
            report[label] = []
            for tile in layer[field]:
                tx, ty = tile["px"]
                t, f = tile["t"], tile["f"]
                check(all(type(v) is int for v in (tx,ty,t,f)) and f in range(4)
                      and 0 <= t < sheet["__cWid"] * sheet["__cHei"], "Invalid LDtk tile: " + name)
                report[label].append([tx+x, ty+y, t, f])
                result["tiles"] += 1
                result["auto"] += int(label == "auto")
        for entity in layer["entityInstances"]:
            key = entity["iid"]
            check(meaningful(key) and key not in result["entities"], "Duplicate or invalid LDtk entity IID")
            typ = types[entity["defUid"]]
            used["entity:" + str(entity["defUid"])] = typ
            check(typ["identifier"] == entity["__identifier"] and meaningful(typ["identifier"]),
                  "LDtk entity type mismatch: " + key)
            fields = unique(entity["fieldInstances"], "__identifier")
            fields_by_id = unique(typ["fieldDefs"], "identifier")
            check(fields.keys() == fields_by_id.keys(), "Missing or unknown LDtk fields: " + key)
            for field, instance in fields.items():
                check(meaningful(field), "Invalid LDtk field identifier")
                value = instance["__value"]
                check(value is not None or fields_by_id[field]["canBeNull"], "Required LDtk field: " + field)
                if instance["__type"] in ("EntityRef", "Array<EntityRef>") and value is not None:
                    check(isinstance(value, list) == (instance["__type"] == "Array<EntityRef>"),
                          "LDtk entity reference type mismatch: " + field)
                    for ref in value if isinstance(value, list) else [value]:
                        if ref is None:
                            continue
                        check(all(meaningful(ref[k]) for k in ("entityIid", "layerIid", "levelIid")),
                              "Invalid LDtk reference: " + field)
                        target = resolve(ref["levelIid"])
                        world = world_ids.get(ref["levelIid"])
                        check(not world or ref.get("worldIid") == world, "Wrong LDtk world: " + field)
                        check(any(l["iid"] == ref["layerIid"] and
                                  any(e["iid"] == ref["entityIid"] for e in l["entityInstances"])
                                  for l in target["layerInstances"]), "Broken LDtk entity reference: " + field)
                        result["refs"].append((key, field, ref["levelIid"], ref["entityIid"]))
            px, py = entity["px"]
            result["entities"][key] = dict(entity=typ["identifier"], x=px+x, y=py+y,
                                           fields={k:v["__value"] for k,v in fields.items()})
    # A sibling room changing in the same project must not invalidate this room.
    snapshot = [project["jsonVersion"], world_ids.get(iid), levels[iid], level, used]
    hashes[source] = hashlib.sha256(json.dumps(snapshot, sort_keys=True).encode()).hexdigest()
    return result


def inspect(root, item, attach, hashes, cache):
    try:
        return read_level(root, item, attach, hashes, cache)
    except (TypeError, KeyError, IndexError, AttributeError, OverflowError) as exc:
        raise ValueError("Malformed LDtk data: " + str(exc)) from exc


def compare(source, scene, objects, item):
    check(set(source["assets"]) <= set(item.get("assets", [])), "Register LDtk tilesets in map assets")
    check((source["width"],source["height"]) == (scene["width"],scene["height"]), "LDtk level size differs")
    actual = scene.get("ldtk")
    check(isinstance(actual, dict) and source["iid"] == actual.get("level_iid"), "Export imported LDtk level_iid")
    layers = actual.get("layers")
    check(isinstance(layers, dict) and source["layers"].keys() == layers.keys(), "LDtk imported layers differ")
    for name, expected in source["layers"].items():
        observed = layers[name]
        check(isinstance(observed, dict) and observed.keys() == expected.keys(), "LDtk layer fields differ: " + name)
        for field, value in expected.items():
            check(json.dumps(observed[field]) == json.dumps(value), "LDtk " + field + " differ: " + name)
    check(scene.get("tiles") == source["tiles"], "LDtk imported tile count differs")
    check(source["entities"].keys() == objects.keys(), "LDtk entity IIDs differ")
    for key, expected in source["entities"].items():
        for field, value in expected.items():
            check(json.dumps(objects[key].get(field), sort_keys=True) == json.dumps(value, sort_keys=True),
                  "LDtk imported " + field + " differs: " + key)
