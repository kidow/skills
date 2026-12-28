"""Local shader records. Never run project code during dashboard refresh."""
import hashlib
import palette_page
import shader_production
import material_review
from map_page import asset_id
from html import escape
import json
from pathlib import Path
from urllib.parse import quote
import re

from evidence import meaningful, local_file

MARKER = "<!doctype html>\n<!-- game-development shader lab v1 -->"
FIELDS = {"material":"Material and scene", "decision":"Engine / custom / baked comparison",
          "style":"Design baseline", "rights":"Code and input rights", "performance":"Minimum device GPU results",
          "compile":"Cold compilation", "targets":"Resolution and aspect ratios", "fallback":"Fallback",
          "comfort":"Motion and flash review", "observed":"Gameplay observations"}
DEFAULT = dict(color="#80d8ff", speed=1, intensity=1, scale=1)


def presets_ok(values):
    if not isinstance(values, dict) or not values:
        return False
    first = next(iter(values.values()))
    if not isinstance(first, dict) or not set(DEFAULT) <= set(first) <= set(DEFAULT) | {"density", "distortion"}:
        return False
    return all(
        meaningful(name) and isinstance(p, dict) and p.keys() == first.keys()
        and isinstance(p["color"], str) and re.fullmatch("#[0-9a-fA-F]{6}", p["color"])
        and all(type(p[k]) in (float, int) and low <= p[k] <= high
                for k, low, high in (("speed", 0, 4), ("intensity", 0, 2), ("scale", .1, 4),
                                     ("density", 0, 16), ("distortion", 0, 1)) if k in p)
        for name, p in values.items())


def assess(root, entry, row, status, systems):
    s = entry.setdefault("shader", {})
    if not isinstance(s, dict):
        raise ValueError("Expected a shader object")
    missing = [label for key, label in FIELDS.items() if not meaningful(s.get(key))]
    if s.get("mode") not in ("runtime", "baked"):
        missing.append("runtime or baked mode")
    if s.get("passed") is not True:
        missing.append("verify in engine")
    if "algorithm" in s and (not meaningful(s["algorithm"]) or s["algorithm"] not in systems):
        missing.append("link a registered algorithm")
    origin = entry.get("provenance")
    external = origin is not None or "oga" in entry or s.get("authoring") != "original"
    allowed = not external or (s.get("authoring") == "external" and bool(origin)
                               and meaningful(origin.get("approval")) and origin.get("commercial") is True
                               and status != "Missing")
    if not allowed:
        missing.append("external code clearance and owner approval")
    deps = s.get("dependencies", [])
    if not isinstance(deps, list) or not all(meaningful(p) for p in deps):
        raise ValueError("Expected shader dependency paths")
    hashes = {}
    captures = []
    if "production" in s:
        entry["production_view"], captures = shader_production.collect(s["production"], missing)
    evidence = [s.get("before"), s.get("after"), *captures]
    for name in [entry["source"], *deps, *evidence]:
        file = local_file(root, name) if meaningful(name) else None
        if not file:
            missing.append("local file " + str(name or "(capture)"))
            continue
        if name in evidence and file.suffix.lower() not in (
                ".png", ".jpg", ".jpeg", ".webp", ".gif", ".apng", ".avif", ".mp4", ".webm", ".mov"):
            missing.append("image or video evidence")
        if name in hashes:
            continue
        digest = hashlib.sha256()
        with file.open("rb") as stream:
            for block in iter(lambda: stream.read(65536), b""):
                digest.update(block)
        hashes[name] = digest.hexdigest()
    if not all(meaningful(s.get(k)) for k in ("before", "after")) or hashes.get(s["before"]) == hashes.get(s["after"]):
        missing.append("distinct before and after evidence")
    source = entry["source"]
    entry["shader_id"] = "fx-" + hashlib.sha256(source.encode()).hexdigest()[:16]
    entry["shader_snapshot"] = dict(record=s, files=hashes)
    if "production" not in s:
        previous = row.get("snapshot", {}).get("shader")
        if row.get("status") != "Verified" or previous != entry["shader_snapshot"]:
            # Sync must never turn an incomplete new record into a legacy review.
            entry["shader_snapshot"]["production_required"] = True
            entry["production_view"], _ = shader_production.collect(None, missing)
    else:
        seen = {hashes[n] for n in evidence[:2] if meaningful(n) and n in hashes}
        for _, capture in entry["production_view"].get("layers", []):
            if capture in hashes:
                if hashes[capture] in seen:
                    missing.append("distinct intermediate captures")
                seen.add(hashes[capture])
    if "webgl_review" in s:
        if not presets_ok(s.get("presets", {"Default": DEFAULT})):
            missing.append("valid WebGL presets")
        elif (allowed and meaningful(s.get("rights")) and source in hashes and
              hashes[source] == s["webgl_review"] and source.lower().endswith((".frag", ".glsl"))
              and local_file(root, source).stat().st_size <= 131072):
            raw = local_file(root, source).read_bytes()
            if hashlib.sha256(raw).hexdigest() == hashes[source]:
                entry["fragment"] = raw.decode("utf8", errors="replace")
        else:
            missing.append("review local WebGL source again or remove live preview")
    if missing:
        status = "Missing"
    elif status == "Verified" and row.get("snapshot", {}).get("shader") != entry["shader_snapshot"]:
        status = "Needs verification"
        missing.append("review changed shader or evidence")
    entry["shader_note"] = " · ".join(dict.fromkeys(missing))
    entry["shader_review"] = shader_production.review_label(entry)
    return status


def summary(entry):
    s = entry["shader"]
    text = " · ".join(str(s.get(k, "")) for k in ("mode","material","performance"))
    return (f'<p><a href="shader-lab.html#{entry["shader_id"]}">Shader Lab</a> · {escape(text)}</p>'
            f'<p>{escape(entry["shader_note"])}</p>')


def render(root, rows, style, badge, preview, palettes=None):
    rows = list(rows)
    cards = []
    surfaces = {}
    for entry, _, state in rows:
        shader = entry.get("surface", {}).get("shader")
        if shader:
            surfaces.setdefault(shader, []).append((entry, state))
    for e, _, status in rows:
        if "shader_snapshot" not in e:
            continue
        s = e["shader"]
        source = escape(e["source"])
        if local_file(root, e["source"]) and Path(e["source"]).suffix.lower() in (
                ".frag", ".glsl", ".gdshader", ".hlsl", ".shader", ".wgsl", ".usf"):
            source = f'<a href="../../{quote(e["source"])}" download>{source}</a>'
        parts = [f'<article id="{e["shader_id"]}"><h2>{escape(e["name"])}</h2>{badge(status)}',
                 summary(e), f'<p>Source · {source} · {escape(str(s.get("authoring","")))}</p>']
        if "origin" in e:
            parts.append(f'<p>{escape(e["origin"])} · {escape(e["origin_reason"])}</p>')
        if meaningful(s.get("algorithm")):
            parts.append(f'<a href="algorithms.html#alg.{escape(s["algorithm"])}">Algorithms ↗</a>')
        parts.append('<div class="pair">')
        for k in ("before","after"):
            media = preview(root, s.get(k))
            parts.append(f'<div><h3>{k.title()}</h3>{media or "Capture needed"}</div>')
        parts.append("</div>")
        parts.append(shader_production.render(root, e, preview))
        for entry, state in surfaces.get(e["source"], []):
            parts.append(material_review.link(entry, state, asset_id, badge))
            fallback = entry["material"].get("fallback")
            if meaningful(fallback):
                parts.append(f'<p>Material fallback · {escape(fallback)}</p>')
            parts.append('<div class="pair">')
            for title, path in entry["surface"]["states"].items():
                parts.append(f'<div><h4>{escape(title)}</h4>{preview(root, path)}</div>')
            parts.append('</div>')
        if palettes:
            parts.append(palette_page.effect(palettes.effects.get(e["source"])))
        if "fragment" in e:
            presets = escape(json.dumps(s.get("presets", {"Default": DEFAULT})), quote=True)
            parts.append(f'<div class="lab" data-presets="{presets}"><details><summary>Reviewed fragment</summary>'
                         f'<pre>{escape(e["fragment"])}</pre></details></div>')
        for k, title in FIELDS.items():
            if meaningful(s.get(k)):
                parts.append(f'<p><strong>{title}</strong> · {escape(s[k])}</p>')
        parts.append('<p>Dependencies · ' + escape(", ".join(s.get("dependencies", [])) or "None") + '</p></article>')
        cards.append("".join(parts))
    script = Path(__file__).with_suffix(".js").read_text(encoding="utf8")
    return f"""{MARKER}
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Shader Lab</title><style>{style}
.pair{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr));gap:1rem}}
article{{margin:2rem 0;overflow-wrap:anywhere}}article img,article video,canvas{{max-width:100%;height:auto}}
.lab pre{{overflow:auto;max-height:18rem}}.lab label,.lab button{{display:inline-block;margin:.4rem}}
.lab canvas,.lab output{{display:block}}.lab output{{white-space:pre-wrap}}
</style><body><main><nav><a href="dashboard.html#checklist">Checklist</a> · <a href="asset-library.html">Asset Library</a> ·
<a href="algorithms.html">Algorithms</a> · <a href="design-system.html">Design System</a></nav>
<h1>Shader Lab</h1><p>Before and after captures come from the game. Optional WebGL previews run locally on Play.
Browser previews do not verify engine performance.</p>
{"".join(cards) or "<p>No custom or critical effects registered.</p>"}</main><script>{script}</script></body></html>"""
