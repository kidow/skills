"""Read-only map evidence and cross-map checks for local dashboards."""
from collections import deque
import hashlib
import json
from pathlib import Path
import re

import algorithms
import asset_library
import ldtk_audit
import tiled_audit
from evidence import local_file, meaningful, read, version

MARKER = "<!doctype html>\n<!-- game-development maps v1 -->"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def positive(n):
    return type(n) is int and n > 0


def names(values):
    return isinstance(values, list) and all(meaningful(v) for v in values) and len(set(values)) == len(values)


def record(root, item, cache, selecting):
    data = {}
    def attach(name):
        file = local_file(root, name) if meaningful(name) else None
        require(file, "Missing project file: " + str(name))
        if name not in data:
            h = hashlib.sha256()
            with file.open("rb") as stream:
                for block in iter(lambda: stream.read(65536), b""):
                    h.update(block)
            data[name] = h.hexdigest()
        return file

    source = item.get("source")
    require(meaningful(source), "Record map source")
    use_ldtk = "level_iid" in item or (selecting and (
        source.lower().endswith(".ldtk") or str(item.get("editor", "")).lower().startswith("ldtk")))
    if not use_ldtk:
        attach(source)
    extra = item.get("dependencies", [])
    require(names(extra), "Declare dependencies as unique paths")
    for name in extra:
        attach(name)
    path = attach(item.get("export"))
    require(path.suffix.lower() == ".json" and path.stat().st_size <= 4000000, "Use a compact JSON map export")
    scene = json.loads(path.read_bytes())
    require(isinstance(scene, dict) and scene.get("id") == item["id"], "Map export ID mismatch")
    w, h = scene.get("width"), scene.get("height")
    require(positive(w) and positive(h), "Export positive preview dimensions")
    layers = scene.get("layers")
    require(isinstance(layers, dict) and layers, "Export aligned image layers")
    for label, image in layers.items():
        require(meaningful(label) and attach(image).suffix.lower() in (".png",".jpg",".jpeg",".webp"),
                "Use named raster layers")
    objects = scene.get("objects", [])
    require(isinstance(objects, list), "Expected objects list")
    ids = {}
    for obj in objects:
        require(isinstance(obj, dict) and meaningful(obj.get("kind")) and meaningful(obj.get("id")),
                "Name each object and its kind")
        key = obj["id"]
        require(key not in ids, "Duplicate object " + key)
        ids[key] = obj
        x,y = obj.get("x"),obj.get("y")
        dx,dy = obj.get("w",0),obj.get("h",0)
        require(all(type(v) is int for v in (x,y,dx,dy)) and 0 <= x < w and 0 <= y < h
                and 0 <= dx <= w-x and 0 <= dy <= h-y, "Out of bounds: " + key)
    for key in ("assets","algorithms"):
        require(names(item.get(key, [])), "Use unique " + key)
    for asset in item.get("assets", []):
        attach(asset)
    if "tmj" in item:
        try:
            count = tiled_audit.count_tiles(attach(item["tmj"]))
        except (KeyError, TypeError, AttributeError) as exc:
            raise ValueError("Invalid Tiled audit export") from exc
        require(count == scene.get("tiles"), "Reconcile occupied tile count with TMJ")
    row = dict(item=item, scene=scene, objects=ids, hashes=data)
    if use_ldtk:
        try:
            row["ldtk"] = ldtk_audit.inspect(root, item, attach, data, cache)
        except (ValueError, OSError, RecursionError) as exc:
            row["source_error"] = str(exc)
    return row


def walk_grid(row):
    scene = row["scene"]
    grid = scene.get("walk")
    if grid is None:
        return
    require(isinstance(grid,list) and grid and all(isinstance(line,str) and re.fullmatch(r"[.#]+",line)
            and len(line)==len(grid[0]) for line in grid) and len(grid)*len(grid[0])<=262144,
            "Use rectangular walk rows of . and #")
    def point(obj):
        return (obj["x"]*len(grid[0])//scene["width"],obj["y"]*len(grid)//scene["height"])
    starts = [point(o) for o in row["objects"].values() if o["kind"]=="spawn"]
    require(starts, "Walk grid needs a spawn")
    targets = {point(o) for o in row["objects"].values() if o.get("required") is True}
    if targets:
        require(len(set(starts))*len(grid)*len(grid[0]) <= 4000000, "Use engine route checks for large spawn sets")
    for start in set(starts):
        require(grid[start[1]][start[0]]==".", "Spawn inside blocked cell")
        if not targets:
            continue
        seen = {start}
        queue = deque([start])
        while queue:
            x,y = queue.popleft()
            for a,b in ((x-1,y),(x+1,y),(x,y-1),(x,y+1)):
                if 0<=b<len(grid) and 0<=a<len(grid[0]) and grid[b][a]=="." and (a,b) not in seen:
                    seen.add((a,b))
                    queue.append((a,b))
        require(targets <= seen, "Unreachable required target")


def verify(row, registry, assets, systems, current, stale):
    item, scene = row["item"], row["scene"]
    require("source_error" not in row, row.get("source_error", ""))
    if "ldtk" in row:
        ldtk_audit.compare(row["ldtk"], scene, row["objects"], item)
        if row["ldtk"]["auto"]:
            require(meaningful(scene.get("auto_preview")) and scene.get("auto_preview") in scene["layers"] and len(scene["layers"]) > 1,
                    "Export a separate auto_preview layer for comparison")
    walk_grid(row)
    destinations = {}
    for obj in row["objects"].values():
        if obj["kind"] == "portal":
            target = obj.get("target")
            other = registry.get(target) if meaningful(target) else None
            arrival = obj.get("arrival")
            require(other and meaningful(arrival) and arrival in other.get("objects", {}),
                    "Check portal destination and arrival: " + obj["id"])
            if "ldtk" in row:
                refs = [(level, dest) for key, _, level, dest in row["ldtk"]["refs"] if key == obj["id"]]
                if refs:
                    require(other.get("item", {}).get("source") == item["source"] and
                            (other["item"].get("level_iid"), arrival) in refs, "LDtk portal reference differs")
            destinations.setdefault(target, {})[arrival] = other["objects"][arrival]
            grid = other["scene"].get("walk")
            if grid is not None:
                dest = other["objects"][arrival]
                try:
                    require(grid[dest["y"]*len(grid)//other["scene"]["height"]][dest["x"]*len(grid[0])//other["scene"]["width"]] == ".",
                            "Portal arrives in blocked cell")
                except (IndexError, TypeError, KeyError) as exc:
                    raise ValueError("Check destination navigation grid") from exc
    for name in item.get("assets", []):
        require(name in assets, "Register asset: " + name)
    for key in item.get("algorithms", []):
        require(key in systems, "Register algorithm: " + key)
    for field in ("editor","approval","revision"):
        require(meaningful(item.get(field)), "Record " + field)
    require(item.get("kind") in ("authored","generated","hybrid"), "Choose map kind")
    if item["kind"] != "authored":
        seeds = scene.get("seeds")
        require(names(seeds) and len(seeds)==4 and meaningful(scene.get("replay")), "Confirm four distinct seed replays")
        if item["kind"]=="hybrid":
            require(meaningful(item.get("generator_approval")), "Record generator approval")
    if "tiles" in scene:
        require(type(scene["tiles"]) is int and scene["tiles"]>=0 and scene.get("tiles_valid") is True,
                "Validate tile references")
    imported = scene.get("imported_ids")
    require(names(imported) and set(imported)==set(row["objects"]), "Reconcile source and imported object IDs")
    for field in ("routes","collision","zones","play","performance"):
        require(meaningful(scene.get(field)), "Record engine check: " + field)
    require(scene.get("passed") is True, "Resolve failed engine checks")
    if stale or not meaningful(current) or scene.get("build")!=current:
        return "Needs verification","Capture the current build"
    payload = [{k:v for k,v in item.items() if k!="reviewed"},row["hashes"],destinations]
    row["stamp"] = hashlib.sha256(json.dumps(payload,sort_keys=True).encode()).hexdigest()
    if item.get("reviewed")!=row["stamp"]:
        return "Needs verification","Review map and exported evidence"
    return "Verified",scene["play"]


def selection(choice, registry):
    row = dict(key="editor.selection", status="Missing", note="Record the editor trial in maps.json")
    if not isinstance(choice, dict):
        return row
    row["selection"] = choice
    for field in ("editor", "reason", "representative", "iteration", "integration"):
        if not meaningful(choice.get(field)):
            row["note"] = "Record editor selection · " + field
            return row
    sample = registry.get(choice["representative"])
    if not sample or sample.get("item", {}).get("editor") != choice["editor"]:
        row["note"] = "Match the representative map and selected editor"
    elif choice.get("uncertainty") and not (meaningful(choice["uncertainty"]) and meaningful(choice.get("comparison"))):
        row["note"] = "Compare the same edit in the alternative editor"
    elif sample["status"] != "Verified":
        row.update(status="Needs verification", note="Verify representative map · " + sample["key"])
    else:
        row.update(status="Verified", note=choice["editor"] + " · " + choice["reason"])
    return row


def inspect(root, stale=False, library=None):
    try:
        data = json.loads(read(root/"maps.json") or "{}")
        require(isinstance(data,dict) and isinstance(data.get("maps",[]),list), "Check maps.json")
        if not data.get("maps"):
            require(meaningful(data.get("excluded")), "Register playable spaces or explain why routes do not matter in maps.json")
            return [dict(key="scope",status="N/A",note=data["excluded"])]
        require(not data.get("excluded"), "Remove exclusion when maps exist")
        registry, cache = {}, {}
        selecting = "editor_selection" in data
        for item in data["maps"]:
            key = item.get("id") if isinstance(item,dict) else None
            require(isinstance(key,str) and re.fullmatch("[a-z][a-z0-9-]*",key) and key not in registry
                    and key!="scope", "Use unique lowercase map IDs")
            try:
                registry[key] = record(root,item,cache,selecting)
            except (ValueError,OSError,RecursionError) as exc:
                registry[key] = dict(status="Missing",note=str(exc))
            registry[key]["key"] = key
        if library is None:
            library = asset_library.load(root,stale=stale)
        assets = {entry["source"] for entry,_,_ in library}
        systems = {r[0][4:] for r in algorithms.inspect(root,stale) if r[0]!="alg.scope"}
        current = version(root)
        for row in registry.values():
            if "scene" in row:
                try:
                    row["status"],row["note"] = verify(row,registry,assets,systems,current,stale)
                except (ValueError,OSError,RecursionError) as exc:
                    row.update(status="Missing",note=str(exc))
        if selecting:
            registry["editor.selection"] = selection(data["editor_selection"], registry)
        return list(registry.values())
    except (ValueError,OSError,RecursionError) as exc:
        return [dict(key="scope",status="Missing",note=str(exc))]
