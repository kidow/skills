"""Read-only raster and annotated world previews."""
from html import escape
from pathlib import Path
from urllib.parse import quote
import hashlib
import math
import palette_page
import material_review
import re


def asset_id(name):
    return "asset-" + hashlib.sha256(name.encode()).hexdigest()[:16]


def overview(rows):
    keys = [r["key"] for r in rows if "scene" in r]
    if not keys:
        return ""
    cols = min(4, math.ceil(math.sqrt(len(keys))))
    coords = {key:(110+220*(i%cols),55+110*(i//cols)) for i,key in enumerate(keys)}
    links, nodes = [], []
    for row in rows:
        key = row["key"]
        if key not in coords:
            continue
        x,y = coords[key]
        for obj in row["objects"].values():
            target = obj.get("target")
            if obj["kind"]=="portal" and isinstance(target,str) and target in coords:
                a,b = coords[target]
                links.append(f'<line x1="{x}" y1="{y}" x2="{a}" y2="{b}" stroke="#527387" stroke-width="3"/>')
        nodes.append(f'<a href="#map-{key}"><rect x="{x-95}" y="{y-21}" width="190" height="42" rx="5" fill="#15394b"/>'
                     f'<text x="{x}" y="{y+5}" text-anchor="middle" fill="white">{escape(key[:22])}</text></a>')
    return (f'<h2>World connections</h2><p>Portal links · schematic layout</p><svg role="group" aria-label="World links" '
            f'viewBox="0 0 {cols*220} {110*math.ceil(len(keys)/cols)}">{"".join(links+nodes)}</svg>')


def grid_overlay(name, report, legend):
    width, _, size, ox, oy = report["grid"]
    cells = report["cells"]
    paths = {}
    i = 0
    while i < len(cells):
        value = cells[i]
        start = i
        i += 1
        while i < len(cells) and i % width and cells[i] == value:
            i += 1
        if value:
            x, y = start % width, start // width
            paths.setdefault(value, []).append(f"M{x} {y}h{i-start}v1H{x}Z")
    shapes, labels = [], []
    for value, path in sorted(paths.items()):
        entry = legend[value]
        color = str(entry.get("color", ""))
        if not re.fullmatch(r"#[0-9a-fA-F]{6}", color):
            color = f"hsl({value*137%360} 75% 60%)"
        label = escape(str(entry.get("identifier") or value))
        shapes.append(f'<path fill="{color}" d="{"".join(path)}"><title>{label}</title></path>')
        labels.append(f'<span style="background:{color}" aria-hidden="true">　</span> {value} {label}')
    overlay = f'<g style="display:none" opacity=".68" transform="translate({ox} {oy}) scale({size})">{"".join(shapes)}</g>'
    return overlay, f'<p>{escape(name)} · {size}px · {" · ".join(labels) or "Empty grid"}</p>'


def trial(row, badge):
    fields = row.get("selection", {})
    details = []
    for key in ("editor", "reason", "iteration", "integration", "uncertainty", "comparison"):
        if fields.get(key):
            details.append(f'<dt>{key.title()}</dt><dd>{escape(str(fields[key]))}</dd>')
    sample = fields.get("representative")
    link = (f'<a href="#map-{sample}">Representative map · {sample}</a>'
            if isinstance(sample, str) and re.fullmatch("[a-z][a-z0-9-]*", sample) else "")
    return (f'<article id="map-editor.selection"><h2>Editor selection</h2>{badge(row["status"])} '
            f'{escape(row["note"])}<dl>{"".join(details)}</dl>{link}</article>')


def render(rows, style, badge, palettes=None, assets=()):
    surfaces = {e["source"]:(e, status) for e, _, status in assets if "surface" in e}
    gallery, cards = [], []
    decision = ""
    for row in rows:
        key = row["key"]
        if key == "editor.selection":
            decision = trial(row, badge)
            continue
        parts = [f'<article id="map-{key}"><h2>{key}</h2>{badge(row["status"])} · {escape(row["note"])}']
        scene = row.get("scene")
        if scene:
            item = row["item"]
            w,h = scene["width"],scene["height"]
            controls, layers, objects = [], [], []
            for name, file in scene["layers"].items():
                layers.append(f'<image width="{w}" height="{h}" href="../../{quote(file)}"/>')
                controls.append(escape(name) + (" · Auto paint" if name == scene.get("auto_preview") else ""))
            gallery.append(f'<a href="#map-{key}"><svg viewBox="0 0 {w} {h}">{"".join(layers)}</svg>{key}</a>')
            audit = row.get("ldtk")
            legends = []
            hidden = set()
            if audit:
                parts.append(f'<p>LDtk · {escape(audit["name"])} · {audit["auto"]} auto tiles · '
                             f'{len(audit["refs"])} entity links</p>')
                for name, report, legend in audit["grids"]:
                    overlay, legend_html = grid_overlay(name, report, legend)
                    hidden.add(len(controls))
                    controls.append("IntGrid · " + escape(name))
                    layers.append(overlay)
                    legends.append(legend_html)
                if audit["refs"]:
                    links = "".join(f'<li>{escape(k)} · {escape(field)} → {escape(level)} / {escape(dest)}</li>'
                                    for k,field,level,dest in audit["refs"])
                    legends.append(f'<details><summary>Source entity links</summary><ul>{links}</ul></details>')
            kinds = {}
            for obj in row["objects"].values():
                kind = obj["kind"]
                x,y = obj["x"],obj["y"]
                label = escape(kind + " · " + obj["id"])
                if audit and obj["id"] in audit["entities"]:
                    entity = audit["entities"][obj["id"]]
                    label += " · " + escape(entity["entity"])
                shape = (f'<rect x="{x}" y="{y}" width="{obj["w"]}" height="{obj["h"]}" fill-opacity=".26"/>'
                         if obj.get("w") and obj.get("h") else f'<circle cx="{x}" cy="{y}" r="{max(w,h)/105}"/>')
                kinds.setdefault(kind,[]).append(f'<g><title>{label}</title>{shape}</g>')
                if kind=="portal" and isinstance(obj.get("target"),str) and re.fullmatch("[a-z][a-z0-9-]*", obj["target"]):
                    label += f' → <a href="#map-{obj["target"]}">{obj["target"]}</a> · {escape(str(obj.get("arrival","")))}'
                objects.append(f'<li>{label} ({x}, {y})</li>')
            for i,(kind,shapes) in enumerate(kinds.items()):
                controls.append(escape(kind))
                layers.append(f'<g fill="hsl({i*137%360} 90% 58%)" stroke="#102735" stroke-width="{max(w,h)/650}">{"".join(shapes)}</g>')
            parts.append(f'<p>{escape(str(item.get("editor","")))} · {w} × {h} px · {len(objects)} objects · '
                         f'{escape(str(scene.get("tiles","—")))} tiles</p>')
            parts.append(f'<p>Source · {escape(item["source"])} · Revision {escape(str(item.get("revision","")))} · '
                         f'Approval {escape(str(item.get("approval","")))}</p>')
            parts.append('<div class="viewer"><button>−</button> <button>+</button> <button>Reset</button> ')
            parts.extend(f'<label><input type="checkbox" {"" if i in hidden else "checked"}>{label}</label> '
                         for i,label in enumerate(controls))
            parts.append(f'<svg viewBox="0 0 {w} {h}" aria-label="Map {key}"><g>{"".join(layers)}</g></svg></div>')
            parts.extend(legends)
            if palettes:
                parts.append(palette_page.region(palettes.maps.get(key), palettes, asset_id))
            parts.append(f'<details><summary>Objects and portals</summary><ul>{"".join(objects)}</ul></details>')
            for asset in item.get("assets",[]):
                if asset in surfaces:
                    entry, status = surfaces[asset]
                    parts.append(material_review.link(entry, status, asset_id, badge))
                    continue
                parts.append(f'<a href="asset-library.html#{asset_id(asset)}">{escape(asset)}</a> ')
            for alg in item.get("algorithms",[]):
                parts.append(f'<a href="algorithms.html#alg.{quote(alg)}">Algorithm · {escape(alg)}</a> ')
            for field in ("routes","collision","zones","play","performance","seeds","replay"):
                if field in scene:
                    parts.append(f'<p>{field.title()} · {escape(str(scene[field]))}</p>')
            if "stamp" in row:
                parts.append(f'<details><summary>Review fingerprint</summary><code>{row["stamp"]}</code></details>')
        cards.append("".join(parts)+"</article>")
    js = Path(__file__).with_suffix(".js").read_text(encoding="utf8")
    return f"""<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Maps</title><style>{style}
.gallery{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(180px,100%),1fr));gap:1rem}}
svg{{display:block;width:100%;max-height:55vh}}.gallery svg{{height:130px}}.viewer svg{{height:55vh;background:#15212b;cursor:grab;touch-action:none}}
.viewer button,.viewer label{{display:inline-block;padding:.55rem}}article{{margin-block:2rem;overflow-wrap:anywhere}}
</style><body><main><nav><a href="dashboard.html#checklist">Checklist</a> · <a href="asset-library.html">Asset Library</a> ·
<a href="algorithms.html">Algorithms</a> · <a href="design-system.html">Design System</a> · <a href="shader-lab.html">Shader Lab</a> ·
<a href="accessibility.html">Accessibility</a> · <a href="multiplayer.html">Multiplayer</a></nav>
<h1>Maps</h1><p>Read-only exports · drag to pan, zoom with + or − and toggle layers.</p>
{decision}{overview(rows)}<div class="gallery">{"".join(gallery)}</div>{"".join(cards)}</main><script>{js}</script></body></html>"""
