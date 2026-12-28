"""Local, bounded Microsprite v1 layered RLE interchange. Pillow is lazy."""
import argparse
import hashlib
import json
from itertools import groupby
from pathlib import Path
import re


def require(test, message):
    if not test:
        raise ValueError(message)


def encode(image):
    def base(n):
        return (base(n // 36) if n >= 36 else "") + "0123456789abcdefghijklmnopqrstuvwxyz"[n % 36]
    chunks = []
    for (r, g, b, a), group in groupby(image.getdata()):
        require(a in (0, 255), "Only binary alpha is supported")
        length = sum(1 for _ in group)
        chunks.append(base((r << 16) + (g << 8) + b + 1 if a else 0)
                      + ("*" + base(length) if length > 1 else ""))
    return "~" + ",".join(chunks)


def build(layers, tags, durations, fps=10):
    """layers maps names to equal-length sequences of RGBA Pillow images, bottom first."""
    from PIL import Image
    w, h = next(iter(layers.values()))[0].size
    frames = [Image.new("RGBA", (w, h)) for _ in durations]
    parts = []
    for name, images in layers.items():
        require(len(images) == len(frames), "Missing layer cels")
        parts.append(dict(name=name, frames=[encode(im) for im in images]))
        for im, flat in zip(images, frames):
            require(im.size == (w, h), "Inconsistent cel size")
            flat.alpha_composite(im)
    project = dict(format="microsprite", v=1, w=w, h=h, fps=fps, durations=durations,
                   tags=tags, cur=0, layer=0, layers=parts, frames=list(map(encode, frames)),
                   grid=True, onion=False, scale=1, tool="pen", brush=1,
                   primary=1711149, secondary=16053493)
    unpack(project)
    return project


def decode(row, w, h):
    from PIL import Image
    require(isinstance(row, str) and row.startswith("~") and len(row) <= 12*w*h+1,
            "Expected Microsprite v1 RLE")
    pixels = bytearray()
    for token in row[1:].split(","):
        require(re.fullmatch("[a-z0-9]{1,5}(?:[*][a-z0-9]{1,4})?", token), "Invalid RLE")
        value, _, count = token.partition("*")
        c, n = int(value, 36)-1, int(count or "1", 36)
        require(c <= 0xffffff and 0 < n <= w*h-len(pixels)//4, "Invalid pixel run")
        pixels.extend((bytes(4) if c < 0 else c.to_bytes(3, "big")+bytes([255])) * n)
    require(len(pixels) == w*h*4, "Incomplete frame")
    return Image.frombytes("RGBA", (w, h), bytes(pixels))


def unpack(data):
    from PIL import Image
    require(data["format"] == "microsprite" and data["v"] == 1, "Unsupported format")
    w, h, fps = data["w"], data["h"], data["fps"]
    frames, layers, times = data["frames"], data["layers"], data["durations"]
    n = len(frames)
    require(all(type(x) is int and 1 <= x <= 128 for x in (w,h,fps))
            and 1 <= n <= 512 and n*w <= 16384 and 1 <= len(layers) <= 32
            and n*w*h*len(layers) <= 8388608, "Unsupported sheet or layer size")
    require(len(times) == n and all(type(t) is int and 20 <= t <= 5000 for t in times),
            "Expected frame durations in milliseconds")
    require(all(len(part["frames"]) == n and part["name"].strip() for part in layers),
            "Missing layer or cel")
    clips = []
    seen = {"default"}
    for tag in data["tags"]:
        name, a, b = tag["name"], tag["from"], tag["to"]
        require(isinstance(name, str) and name.strip() and name not in seen
                and type(a) is type(b) is int and 0 <= a <= b < n, "Invalid or duplicate tag")
        seen.add(name)
        clips.append(dict(name=name, start=a, count=b-a+1, width=w, height=h,
                          fps=fps, durations=times[a:b+1]))
    require(clips, "Name at least one action")
    sheet = Image.new("RGBA", (n*w, h))
    for i, row in enumerate(frames):
        flat = decode(row,w,h)
        stack = Image.new("RGBA",(w,h))
        for part in layers:
            stack.alpha_composite(decode(part["frames"][i],w,h))
        require(stack.tobytes() == flat.tobytes(), f"Layer mismatch at frame {i}")
        sheet.paste(flat,(i*w,0))
    return sheet, clips


def read(path):
    require(path.stat().st_size <= 16777216, "Project exceeds 16 MiB")
    return json.loads(path.read_text(encoding="utf8"))


def godot(data, png):
    n, w, h = len(data["frames"]), data["w"], data["h"]
    lines = [f'[gd_resource type="SpriteFrames" load_steps={n+2} format=3]',
             f'[ext_resource type="Texture2D" path="{png}" id="1_sheet"]']
    for i in range(n):
        lines.append(f'[sub_resource type="AtlasTexture" id="frame_{i}"]\natlas = ExtResource("1_sheet")\nregion = Rect2({i*w}, 0, {w}, {h})')
    animations = []
    for tag in [{"name":"default","from":0,"to":n-1}] + data["tags"]:
        frames = []
        for i in range(tag["from"], tag["to"]+1):
            duration = data["durations"][i]*data["fps"]/1000
            frames.append('{\n"duration": %g,\n"texture": SubResource("frame_%d")\n}' % (duration,i))
        animations.append('{\n"frames": ['+', '.join(frames)+'],\n"loop": true,\n"name": &'
                          +json.dumps(tag["name"], ensure_ascii=False)+',\n"speed": %d\n}' % data["fps"])
    lines.append('[resource]\nanimations = ['+', '.join(animations)+']')
    return '\n\n'.join(lines)+'\n'


def export(path, folder):
    data = read(path)
    sheet, clips = unpack(data)
    require(re.fullmatch(r"[a-zA-Z0-9_-]+", path.stem), "Use a simple export name")
    folder.mkdir(parents=True, exist_ok=True)
    png, tres, manifest = [folder/(path.stem+ext) for ext in (".png",".tres",".json")]
    require(not any(p.exists() or p.is_symlink() for p in (png,tres,manifest)), "Use a fresh destination")
    with png.open("xb") as f:
        sheet.save(f, format="PNG")
    with tres.open("x", encoding="utf8") as f:
        f.write(godot(data, png.name))
    with manifest.open("x", encoding="utf8") as f:
        json.dump(clips, f, indent=2)


def assess(root, entry, row, status, local):
    spec = entry["microsprite"]
    entry.pop("clips", None)
    entry["sprite_snapshot"] = {"spec": spec}
    try:
        from PIL import Image
        require(isinstance(spec, dict), "Expected Microsprite metadata")
        project = local(root, spec.get("project"))
        require(project, "Missing editable project")
        data = read(project)
        sheet, clips = unpack(data)
        snap = entry["sprite_snapshot"]
        snap["project"] = hashlib.sha256(project.read_bytes()).hexdigest()
        png = local(root, entry["source"])
        require(png, "Missing sprite sheet")
        with Image.open(png) as actual:
            require(actual.format == "PNG" and actual.size == sheet.size and
                    actual.convert("RGBA").tobytes() == sheet.tobytes(), "Re-export mismatched sheet")
        snap["sheet"] = hashlib.sha256(png.read_bytes()).hexdigest()
        entry["clips"] = clips
        if spec.get("resource"):
            resource = local(root, spec["resource"])
            require(resource, "Missing engine resource")
            snap["resource"] = hashlib.sha256(resource.read_bytes()).hexdigest()
        for key in ("anchor", "actions", "engine_test"):
            require(isinstance(spec.get(key), str) and spec[key].strip(), "Record " + key)
        require(row.get("snapshot", {}).get("microsprite") == snap and status == "Verified",
                "Review the current sheet and engine playback")
        return status, "Engine playback reviewed"
    except ImportError:
        note = "Pillow required for local comparison"
    except (ValueError, KeyError, TypeError, AttributeError, OSError, RecursionError, Image.DecompressionBombError) as exc:
        note = str(exc)
    return ("Missing" if status == "Missing" else "Needs verification"), note


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path)
    parser.add_argument("destination", type=Path)
    args = parser.parse_args()
    export(args.project, args.destination)
