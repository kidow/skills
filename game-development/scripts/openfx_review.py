"""Read local OpenFX exports without running the editor or loading external URLs."""
from hashlib import sha256
from html import escape
import json
import math
from pathlib import Path
import os
from urllib.parse import quote
import struct

import design_system
import ui_review
from evidence import meaningful


def require(ok, message):
    if not ok:
        raise ValueError(message)


def png(path, snapshot):
    require(path and path.suffix.lower() == ".png", "Missing exported PNG")
    with path.open("rb") as stream:
        head = stream.read(24)
        require(len(head) == 24 and head[:8] == bytes.fromhex("89504e470d0a1a0a")
                and head[12:16] == b"IHDR", "Invalid PNG header")
        digest = sha256(head)
        for chunk in iter(lambda: stream.read(65536), b""):
            digest.update(chunk)
    snapshot.append(digest.hexdigest())
    return struct.unpack(">II", head[16:])


def rectangle(item, size):
    x, y, w, h = (item[k] for k in ("x", "y", "w", "h"))
    require(all(type(i) is int for i in (x, y, w, h)) and min(x, y) >= 0
            and w > 0 and h > 0 and x+w <= size[0] and y+h <= size[1],
            "Check frame, layer or hit area bounds")
    return x, y, w, h


def inspect_export(root, entry, local, info, files):
    spec = entry["openfx"]
    name = spec["manifest"]
    require(isinstance(name, str), "Specify a local manifest")
    path = local(root, name)
    require(path and path.stat().st_size <= 2_000_000, "Check local atlas.json or layers.json")
    raw = path.read_bytes()
    files.append(sha256(raw).hexdigest())
    data = json.loads(raw)
    preset, settings, frames = data["name"], data["settings"], data["frames"]
    require(meaningful(preset) and isinstance(settings, dict) and isinstance(frames, list)
            and 0 < len(frames) <= 512, "Check preset, settings and frame count")
    size = png(local(root, entry["source"]), files)
    info["Preset"] = preset
    info["Settings"] = json.dumps(settings, ensure_ascii=False, sort_keys=True)
    times = [f["duration"] for f in frames]
    require(all(type(t) in (float, int) and math.isfinite(t) and 0 < t <= 60000 for t in times),
            "Invalid frame durations")
    info["Timing"] = f"{len(times)} frames · {sum(times):.1f} ms"
    if "layers" in frames[0]:
        require(size == (data["width"], data["height"]), "Use the matching full preview PNG")
        layers = [layer for f in frames for layer in f["layers"]]
        require(0 < len(layers) <= 4096 and all(f["layers"] for f in frames), "Check layer count")
        for layer in layers:
            relative = Path(layer["file"])
            require(not relative.is_absolute() and ".." not in relative.parts, "Unsafe layer path")
            layer_path = local(root, str(Path(name).parent / relative))
            require(png(layer_path, files) == rectangle(layer, size)[2:], "Layer dimensions differ")
        info["Layers"] = ", ".join(dict.fromkeys(str(l["name"]) for l in layers))
    else:
        rects = [rectangle(f, size) for f in frames]
        w, h = rects[0][2:]
        require(all(r[2:] == (w, h) and f["filename"] == data["image"]
                    for r, f in zip(rects, frames)), "Use the single-sheet export")
        x, y = data["pivot"]["x"], data["pivot"]["y"]
        require(0 <= x <= w and 0 <= y <= h and type(data["loop"]) is bool
                and min(times) >= 1 and max(w, h) <= 8192, "Invalid pivot, size or timing")
        info["Origin"] = f"{w} × {h} · pivot {x}, {y} · " + ("loop" if data["loop"] else "one shot")
        entry["clips"] = [dict(name=preset, start=0, count=len(times), width=w, height=h,
                               fps=max(1, round(1000 / times[0])), durations=times,
                               coords=[list(r[:2]) for r in rects], loop=data["loop"])]
        size = (w, h)
    entry["fx_bounds"] = (size, {})
    for key in ("buttons", "slots", "borders"):
        rows = data.get("layout", {}).get(key, [])
        if rows:
            areas = [rectangle(r, size) for r in rows]
            entry["fx_bounds"][1][key] = areas
            info[key.title()] = " · ".join(", ".join(map(str, r)) for r in areas)


def dependencies(root, stale):
    rules = {r["id"]: (status, r.get("reviewed")) for _, r, status, _, _ in design_system.inspect(root, stale) if r}
    screens = {key: (status, item.get("stamp")) for key, _, status, _, item, _ in ui_review.collect(root, stale)}
    return rules, screens


def assess(root, entry, row, status, local, refs):
    entry.pop("clips", None)
    entry.pop("fx_bounds", None)
    spec = entry["openfx"]
    info = entry["fx_info"] = {}
    files = []
    snapshot = entry["fx_snapshot"] = dict(spec=spec, files=files)
    try:
        require(isinstance(spec, dict) and entry["category"] in ("UI", "VFX", "Items", "Animations")
                and "microsprite" not in entry, "Register the OpenFX export separately")
        inspect_export(root, entry, local, info, files)
        rules, screens = refs
        ui = entry["category"] == "UI"
        rule, screen = spec.get("rule"), spec.get("screen")
        fields = ["revision", "rights", "approval", "style", "engine_test", "rule"]
        fields += ["screen", "interaction", "localization"] if ui else ["attachment", "timing"]
        missing = [key for key in fields if not meaningful(spec.get(key))]
        require(not missing, "Record " + ", ".join(missing))
        require(spec.get("cleared") is True and spec.get("approved") is True,
                "Confirm graphic rights and owner approval before adoption")
        require(spec.get("passed") is True, "Resolve runtime differences and retest")
        require(rule in rules, "Identify the Design System rule")
        snapshot["rule"] = rules[rule][1]
        if ui:
            require(spec.get("native_ui") is True, "Move text, values, input and states into the engine")
            require(screen in screens and screen != "scope", "Identify the UI Inspector screen")
            snapshot["screen"] = screens[screen][1]
            require(screens[screen][0] == "Verified", "Review UI Inspector evidence")
        if rules[rule][0] != "Verified":
            return "Needs verification", "Review the Design System rule"
        if status != "Verified" or row.get("snapshot", {}).get("openfx") != snapshot:
            return "Needs verification", "Review this export and its engine result"
        return status, "Export and runtime reviewed"
    except (KeyError, ValueError, TypeError, AttributeError, OSError, OverflowError, RecursionError) as exc:
        return "Missing", "OpenFX · " + str(exc)


def details(entry):
    spec = entry["openfx"]
    values = dict(entry["fx_info"])
    if isinstance(spec, dict):
        for key in ("revision", "rights", "approval", "rule", "style", "attachment", "timing",
                    "interaction", "localization", "engine_test"):
            if key in spec:
                values[key.replace("_", " ").title()] = str(spec[key])
    return "".join(f"<p><b>{k}</b> · {escape(v)}</p>" for k, v in values.items())


def card(entry, anchor):
    return (f'<h3>OpenFX</h3><p>{escape(entry["fx_note"])}</p>'
            f'<a href="design-system.html#fx-{anchor}">Design System</a>'
            + (f' · <a href="ui-inspector.html#fx-{anchor}">UI Inspector</a>'
               if entry["category"] == "UI" else "")
            + "<details><summary>Export and review</summary>" + details(entry) + "</details>")


def guides(entry, root):
    if not entry.get("fx_bounds"):
        return ""
    (w, h), groups = entry["fx_bounds"]
    if not groups:
        return ""
    # Layout coordinates are local to a single frame. Never stretch them onto a game capture.
    url = quote(os.path.relpath(root.parent.parent / entry["source"], root))
    result = ['<details><summary>Export bounds · buttons, slots and borders</summary>',
              f'<svg viewBox="0 0 {w} {h}" width="100%" style="max-width:640px" role="img" aria-label="OpenFX export bounds">']
    if not entry.get("clips") or entry["clips"][0]["count"] == 1:
        result.append(f'<image href="{url}" width="{w}" height="{h}"/>')
    else:
        result.append(f'<rect width="{w}" height="{h}" fill="#18263c"/>')
    for group, areas in groups.items():
        for i, (x, y, width, height) in enumerate(areas):
            result.append(f'<rect x="{x}" y="{y}" width="{width}" height="{height}" fill="#00d7ee" '
                          f'fill-opacity=".18" stroke="#00d7ee"><title>{group} {i} · {x}, {y}, {width}, {height}</title></rect>')
    return "".join(result) + "</svg></details>"


def gallery(rows, badge, asset_id, root, inspector=False):
    parts = []
    for entry, _, status in rows:
        if "fx_info" not in entry or (inspector and entry["category"] != "UI"):
            continue
        spec = entry["openfx"]
        anchor = asset_id(entry["source"])
        link = ""
        if isinstance(spec, dict):
            if inspector and meaningful(spec.get("screen")):
                link = f' · <a href="#{escape(spec["screen"])}">Runtime capture</a>'
            elif not inspector and meaningful(spec.get("rule")):
                link = f' · <a href="#rule-{escape(spec["rule"])}">Design rule</a>'
        parts.append(f'<article id="fx-{anchor}"><h3>{escape(entry["name"])}</h3>{badge(status)}'
                     f' · <a href="asset-library.html#{anchor}">Asset Library</a>{link}'
                     f'<p>{escape(entry["fx_note"])}</p>'
                     + (f'<p>{escape(str(spec.get("interaction" if inspector else "style", "")))}</p>'
                        if isinstance(spec, dict) else "")
                     + (guides(entry, root) if inspector else "")
                     + '<details><summary>Export details and review</summary>' + details(entry) + '</details></article>')
    return ('<section><h2>OpenFX</h2>' + "".join(parts) + '</section>') if parts else ""
