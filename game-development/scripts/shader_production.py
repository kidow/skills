"""Review records for shader construction and delivery. No project code runs here."""
from html import escape
import math

from evidence import meaningful

LESSONS = {
    "coordinates": ("Coordinates and uniforms", "03"),
    "shaping-functions": ("Shaping functions", "05"),
    "colors": ("Color ramps and compositing", "06"),
    "distance-fields": ("Distance fields and masks", "07"),
    "transformations": ("Coordinate transformations", "08"),
    "patterns": ("Repeating patterns", "09"),
    "random": ("Seeded variation", "10"),
    "noise": ("Coherent noise", "11"),
    "voronoi": ("Cellular noise and Voronoi", "12"),
    "fbm": ("Fractal Brownian motion and domain warping", "13"),
}
SCOPES = ("standard", "representative", "complex", "issue")
MODES = ("runtime", "baked")


def measurement(value):
    return type(value) in (float, int) and 0 <= value < math.inf


def collect(data, missing):
    """Build a display model and enumerate the media for the existing review hash."""
    if not isinstance(data, dict):
        missing.append("add shader.production for this new or changed effect")
        return {}, []
    view = {}
    captures = []

    def field(obj, key, label):
        value = obj.get(key)
        if meaningful(value):
            return value
        missing.append(label)
        return ""

    for key, label in (("purpose", "gameplay purpose"), ("parameters", "parameter limits and results"),
                       ("overlap", "peak overlap results")):
        view[key] = field(data, key, label)
    if "impact" in data:
        view["impact"] = field(data, "impact", "describe core change")
        view["approval"] = field(data, "approval", "owner approval for core change")
    techniques = data.get("techniques")
    if not isinstance(techniques, list) or not techniques or not all(
            meaningful(t) and (t in LESSONS or t == "other") for t in techniques):
        missing.append("valid production techniques")
        techniques = []
    view["techniques"] = list(dict.fromkeys(techniques))
    scope = data.get("scope")
    if scope not in SCOPES:
        missing.append("production scope")
    else:
        view["scope"] = scope
    layers = data.get("layers", [])
    if not isinstance(layers, list) or (scope in SCOPES[1:] and not layers):
        missing.append("intermediate layer evidence")
        layers = []
    view["layers"] = []
    for layer in layers:
        if not isinstance(layer, dict):
            missing.append("named intermediate layer")
            continue
        name = field(layer, "name", "layer name")
        capture = field(layer, "capture", "layer capture")
        if capture:
            captures.append(capture)
            view["layers"].append((name, capture))

    if data.get("delivery") not in ("clear", "compare"):
        missing.append("delivery choice (clear or compare)")
    if data.get("delivery") == "compare" or "comparison" in data:
        pair = data.get("comparison")
        if not isinstance(pair, dict):
            missing.append("matched runtime and baked comparison")
            return view, captures
        view["scene"] = field(pair, "scene", "matched scene conditions")
        variants = view["variants"] = {}
        for mode in MODES:
            row = pair.get(mode)
            if not isinstance(row, dict):
                missing.append(mode + " comparison")
                continue
            variant = variants[mode] = {}
            for key in ("capture", "response", "quality"):
                variant[key] = field(row, key, mode + " " + key)
            if variant["capture"]:
                captures.append(variant["capture"])
            for key in ("gpu_ms", "memory_mib"):
                if measurement(row.get(key)):
                    variant[key] = row[key]
                else:
                    missing.append(mode + " " + key)
        if len(variants) == 2 and variants["runtime"]["capture"] == variants["baked"]["capture"]:
            missing.append("separate runtime and baked captures")
    return view, captures


def review_label(entry):
    view = entry.get("production_view")
    if view is None:
        return "Existing review"
    if not view:
        return "Production review required"
    scope = view.get("scope")
    parts = [(scope or "unclassified").title(), "Before and after"]
    if scope in SCOPES[1:] or view["layers"]:
        parts.append("Intermediate stages")
    if "variants" in view or entry["shader"]["production"].get("delivery") == "compare":
        parts.append("Runtime vs baked")
    if "impact" in view:
        parts.append("Owner approval")
    return " · ".join(parts)


def render(root, entry, preview):
    view = entry.get("production_view")
    if view is None:
        return "<p>Existing review retained · add production notes on the next edit.</p>"
    if not view:
        return "<p>Production notes required for this effect.</p>"
    lessons = []
    for key in view["techniques"]:
        if key in LESSONS:
            title, chapter = LESSONS[key]
            lessons.append(f'<a href="https://thebookofshaders.com/{chapter}/">{title}</a>')
        else:
            lessons.append("Other")
    parts = [f'<h3>Production · {view.get("scope", "unclassified").title()}</h3>',
             f'<p>{" · ".join(lessons)}</p>']
    for key, label in (("purpose", "Player cue"), ("parameters", "Parameter limits"),
                       ("overlap", "Peak overlap"), ("impact", "Core change"), ("approval", "Approval")):
        if view.get(key):
            parts.append(f'<p><strong>{label}</strong> · {escape(view[key])}</p>')
    if view["layers"]:
        parts.append('<h3>Intermediate stages</h3><div class="pair">')
        for i, (name, path) in enumerate(view["layers"], 1):
            parts.append(f'<div><h4>{i}. {escape(name)}</h4>{preview(root, path)}</div>')
        parts.append('</div><p>See After above for the final composite.</p>')
    if "variants" in view:
        parts.append(f'<h3>Runtime vs baked</h3><p>{escape(view["scene"])}</p><div class="pair">')
        for mode, row in view["variants"].items():
            selected = " · Selected" if mode == entry["shader"].get("mode") else ""
            parts.append(f'<div><h4>{mode.title()}{selected}</h4>{preview(root, row["capture"])}'
                         f'<p>GPU {row.get("gpu_ms", "—")} ms · Memory {row.get("memory_mib", "—")} MiB</p>'
                         f'<p>Response · {escape(row["response"])}</p>'
                         f'<p>Quality · {escape(row["quality"])}</p></div>')
        parts.append("</div>")
    return "".join(parts)
