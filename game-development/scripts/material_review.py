"""Shared surface evidence for local dashboards. Never execute a material recipe."""
from html import escape
import hashlib
from pathlib import Path

import design_system
from evidence import local_file, meaningful

CHANNELS = {"base": "Base color", "normal": "Normal", "roughness": "Roughness",
            "height": "Height", "metallic": "Metallic", "ao": "Occlusion", "mask": "Mask"}
METHODS = ("Matsynth", "scan", "authored", "hybrid")
FIELDS = {"choice": "Selection", "rights": "Rights", "mapping": "UV and scale",
          "import": "Channel import", "observed": "In-game result", "budget": "Target cost"}
IMAGES = (".png", ".jpg", ".jpeg", ".webp", ".avif")


def baselines(root, stale):
    return {r["id"]: (r, status) for area, r, status, _, _ in design_system.inspect(root, stale)
            if r and area == "art" and r["kind"] == "sample"}


def file_hash(root, name, cache):
    if not meaningful(name):
        return None
    if name not in cache:
        path = local_file(root, name)
        if not path:
            return None
        digest = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1048576), b""):
                digest.update(chunk)
        cache[name] = digest.hexdigest()
    return cache[name]


def assess(root, entry, row, status, rules, indexed, systems, cache):
    m = entry.get("material")
    if not isinstance(m, dict):
        m = {}
    gaps = [title for key, title in FIELDS.items() if not meaningful(m.get(key))]
    files = {}
    view = entry["surface"] = {"channels": {}, "states": {}}

    def attach(path, label, image=True):
        if meaningful(path) and (not image or Path(path).suffix.lower() in IMAGES):
            try:
                digest = file_hash(root, path, cache)
            except (OSError, ValueError, RuntimeError):
                digest = None
            if digest:
                files[path] = digest
                return path
        gaps.append("Local " + label)
        return ""

    attach(entry["source"], "source", False)
    for key in ("sample", "scene"):
        view[key] = attach(m.get(key), key)
    if view["sample"] and view["scene"] and files[view["sample"]] == files[view["scene"]]:
        gaps.append("Separate swatch and in-engine capture")
    family = m.get("family")
    rule, baseline = rules.get(family, ({}, "Missing")) if meaningful(family) else ({}, "Missing")
    if not rule:
        gaps.append("Link an art sample rule")
    else:
        view["family"] = family
        view["baseline"] = baseline
        view["reference"] = rule["reference"] if meaningful(rule.get("reference")) else family
        if baseline == "Missing":
            gaps.append("Resolve design baseline")
    if m.get("style") == "different":
        if not all(meaningful(m.get(k)) for k in ("approval", "reason")):
            gaps.append("Resolve deviation or record approval and reason")
        else:
            view["exception"] = m["approval"] + " · " + m["reason"]
    elif m.get("style") != "match":
        gaps.append("Compare approved style")
    if m.get("method") not in METHODS:
        gaps.append("Material method")
    if m.get("method") in ("Matsynth", "hybrid"):
        if not all(meaningful(m.get(k)) for k in ("revision", "recipe")):
            gaps.append("Generator revision and reproducible recipe")
    scale = m.get("width_m")
    if type(scale) not in (int, float) or not 0 < scale < float("inf"):
        gaps.append("Positive width in metres")
    else:
        view["scale"] = scale
    channels = m.get("channels", {})
    if not isinstance(channels, dict) or channels.keys() - CHANNELS.keys():
        gaps.append("Check channel names")
        channels = {}
    for key, path in channels.items():
        view["channels"][key] = attach(path, CHANNELS[key])
    if m.get("mode") not in ("baked", "runtime"):
        gaps.append("Choose baked or runtime")
    if m.get("mode") == "baked" and "base" not in channels:
        gaps.append("Baked base color")
    if not {"base", "normal", "roughness", "height"} <= channels.keys() and not meaningful(m.get("omitted")):
        gaps.append("Explain omitted or generated channels")
    for key in ("states", "inputs"):
        values = m.get(key, {})
        if not isinstance(values, dict) or not all(meaningful(k) for k in values):
            gaps.append("Check " + key)
            continue
        for label, path in values.items():
            linked = attach(path, label, key == "states")
            if key == "states" and linked:
                view["states"][label] = linked
    shader = m.get("shader")
    if shader is not None or m.get("mode") == "runtime":
        if not meaningful(shader) or indexed.get(shader, {}).get("category") != "Shaders":
            gaps.append("Register the runtime shader")
        else:
            view["shader"] = shader
            attach(shader, "shader source", False)
    if m.get("mode") == "runtime" or "states" in m:
        if len({files[p] for p in view["states"].values()}) < 2:
            gaps.append("Two distinct surface states")
        if not meaningful(m.get("fallback")):
            gaps.append("State fallback")
    algorithm = m.get("algorithm")
    if algorithm is not None or m.get("critical") is True:
        if not meaningful(algorithm) or algorithm not in systems:
            gaps.append("Register the critical algorithm")
        else:
            view["algorithm"] = algorithm
    if "critical" in m and type(m["critical"]) is not bool:
        gaps.append("Use a boolean critical flag")
    if m.get("passed") is not True:
        gaps.append("Verify in game")
    entry["material_snapshot"] = dict(record=m, files=files, baseline=rule.get("reviewed"))
    if gaps:
        status = "Missing"
    elif baseline != "Verified" and status != "Missing":
        status = "Needs verification"
        gaps.append("Confirm family baseline")
    elif status == "Verified" and row.get("snapshot", {}).get("material") != entry["material_snapshot"]:
        status = "Needs verification"
        gaps.append("Review changed material or evidence")
    view["note"] = " · ".join(dict.fromkeys(gaps))
    return status


def label(entry):
    m = entry.get("material")
    if not isinstance(m, dict):
        return "Material"
    view = entry["surface"]
    return " · ".join([str(m.get("method", "Material")), str(m.get("mode", "Pending")),
                       str(view.get("scale", "—")) + " m"])


def card(root, entry, preview, anchor):
    view = entry["surface"]
    m = entry["material"] if isinstance(entry.get("material"), dict) else {}
    parts = [f'<p>{escape(label(entry))}</p>']
    if view["note"]:
        parts.append(f'<p class="flag">{escape(view["note"])}</p>')
    if "family" in view:
        parts.append(f'<a href="design-system.html#surface-{anchor}">{escape(view["family"])} · Design System</a>')
    if "shader" in view:
        key = hashlib.sha256(view["shader"].encode()).hexdigest()[:16]
        parts.append(f' · <a href="shader-lab.html#fx-{key}">Shader Lab</a>')
    if "algorithm" in view:
        parts.append(f' · <a href="algorithms.html#alg.{escape(view["algorithm"])}">Algorithms</a>')
    groups = [("Swatch and gameplay", {"Swatch":view["sample"], "Game":view["scene"]}),
              ("PBR channels", {CHANNELS[k]:v for k,v in view["channels"].items()}),
              ("Surface states", view["states"])]
    for title, images in groups:
        if images:
            parts.append(f'<details{" open" if title == "Swatch and gameplay" else ""}><summary>{title}</summary>')
            parts.append('<div class="surface-grid">')
            for key, path in images.items():
                parts.append(f'<div>{escape(key)}{preview(root, path) if path else " · Missing"}</div>')
            parts.append('</div></details>')
    parts.append('<details><summary>Recipe and review</summary>')
    for k, title in {**FIELDS, "revision":"Generator", "recipe":"Recipe", "omitted":"Omitted",
                     "fallback":"Fallback", "approval":"Approval", "reason":"Reason"}.items():
        if meaningful(m.get(k)):
            parts.append(f'<p><strong>{title}</strong> · {escape(m[k])}</p>')
    return "".join(parts) + "</details>"


def link(entry, state, asset_id, badge):
    target = asset_id(entry["source"])
    return (f'<p><a href="asset-library.html#{target}">{escape(entry["name"])}</a> · '
            f'{escape(label(entry))} · {badge(state)}</p>')


def design(root, rows, preview, badge, asset_id):
    groups = {}
    for e, _, status in rows:
        if "surface" not in e:
            continue
        v = e["surface"]
        family = v.get("family", "Unassigned")
        info = v.get("reference", "Link an art sample")
        done = "yes" if status == "Verified" else "no"
        exception = f'<p>Approved exception · {escape(v["exception"])}</p>' if "exception" in v else ""
        groups.setdefault(family, []).append(
            f'<article id="surface-{asset_id(e["source"])}" data-reviewed="{done}">'
            f'<h3>{escape(e["name"])}</h3>{escape(info)}{exception}'
            f'<p>Baseline · {escape(v.get("baseline","Missing"))}</p>'
            f'<div class="pair">{preview(root, v["sample"])}{preview(root, v["scene"])}</div>'
            f'{link(e, status, asset_id, badge)}<p>{escape(v["note"])}</p></article>')
    if not groups:
        return ""
    return '<section><h2>Material families</h2>' + "".join(
        f'<h3>{escape(name)}</h3><div class="grid">{"".join(items)}</div>'
        for name, items in groups.items()) + "</section>"
