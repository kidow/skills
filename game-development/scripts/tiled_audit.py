"""Validate a finite or chunked Tiled JSON audit export with embedded tilesets."""
import json


def count_tiles(path):
    data = json.loads(path.read_bytes())
    if not isinstance(data, dict) or data.get("type") != "map":
        raise ValueError("Expected a Tiled JSON map")
    ranges = []
    for ts in data.get("tilesets", []):
        first, count = ts.get("firstgid"), ts.get("tilecount")
        if type(first) is not int or type(count) is not int or min(first,count)<1 or "source" in ts:
            raise ValueError("Embed tilesets in the TMJ audit copy")
        ids = None if ts.get("image") else {t["id"] for t in ts.get("tiles", [])}
        ranges.append((first,count,ids))
    ranges.sort(key=lambda t:t[0], reverse=True)

    def tile(value):
        if type(value) is not int or not 0 <= value < 2**32:
            raise ValueError("Invalid tile encoding")
        if not value:
            return 0
        gid = value & 0x0fffffff
        for first,count,ids in ranges:
            if gid >= first:
                if (gid-first < count if ids is None else gid-first in ids):
                    return 1
                break
        raise ValueError("Unknown tile GID " + str(gid))

    total = 0
    layers = list(data["layers"])
    while layers:
        layer = layers.pop()
        if layer["type"] == "group":
            layers.extend(layer["layers"])
        elif layer["type"] == "tilelayer":
            for block in layer.get("chunks", [layer]):
                cells = block["data"]
                if not isinstance(cells,list) or len(cells)!=block["width"]*block["height"]:
                    raise ValueError("Check TMJ dimensions and use JSON arrays for audit")
                total += sum(tile(v) for v in cells)
        elif layer["type"] == "objectgroup":
            for obj in layer["objects"]:
                if "gid" in obj:
                    tile(obj["gid"])
    return total
