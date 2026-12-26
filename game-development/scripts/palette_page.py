"""Escaped static palette panels shared by the five dashboard pages."""
from html import escape
import re
from urllib.parse import quote


def swatches(values, limit=64):
    items = []
    for color in list(values)[:limit]:
        items.append(f'<span style="display:inline-flex;align-items:center;gap:.35em;margin:.22em .6em .22em 0">'
                     f'<span aria-hidden="true" style="background:{color};width:1.2em;height:1.2em;'
                     f'border:1px solid #667781;border-radius:3px"></span><code>{color}</code></span>')
    if len(values) > limit:
        items.append(f'<small>+{len(values)-limit} more</small>')
    return "".join(items)


def design(report, badge):
    if not report or not report.checks:
        return ""
    done = all(c[3] in ("Verified", "N/A") for c in report.checks)
    parts = [f'<section id="palettes" data-reviewed="{"yes" if done else "no"}" style="overflow-wrap:anywhere">'
             '<h2>Art directions and palettes</h2><p><a href="accessibility.html#palette-contrast">Contrast and cues</a>'
             ' · <a href="asset-library.html">Source colors</a> · <a href="maps.html">Biomes</a>'
             ' · <a href="shader-lab.html">Shader captures</a></p>']
    for _, ident, title, state, note in report.checks:
        if ident in ("palette.baseline", "palette.record") or state not in ("Verified","N/A"):
            parts.append(f'<p>{badge(state)} {escape(title)} · {escape(note)}</p>')
    parts.append('<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:1rem">')
    for ident, choice in report.choices.items():
        title = "Selected · " if report.selected == ident else ""
        url = choice["url"]
        origin = escape(url)
        if re.fullmatch(r"https://lospec\.com/palette-list/[a-z0-9][a-z0-9-]{0,119}", url):
            origin = f'<a href="{url}" target="_blank" rel="noopener noreferrer">Lospec · original palette ↗</a>'
        parts.append(f'<div><h3>{title}{escape(choice["name"])}</h3><p>{escape(choice["author"])} · '
                     f'{len(choice["colors"])} colors</p>'
                     f'<img alt="{escape(ident)} scene" style="width:100%;aspect-ratio:16/9;object-fit:contain;'
                     f'image-rendering:pixelated" src="../../{quote(choice["scene"])}">'
                     f'<div>{swatches(choice["colors"])}</div><p>{escape(choice["note"])}</p>'
                     f'<small>{origin}</small></div>')
    parts.append("</div>")
    for field in ("research","rights","approval"):
        if field in report.data:
            parts.append(f'<p><b>{field.title()}</b> · {escape(str(report.data[field]))}</p>')
    if report.roles:
        parts.append("<h3>Ordered color roles</h3>")
        for role, values in report.roles.items():
            parts.append(f'<p><strong>{escape(role)}</strong> · {swatches(values)}</p>')
    for name, group in report.groups.items():
        spec = report.data["families"][name]
        variant = ""
        if "variant_of" in spec:
            variant = " · variant of " + escape(str(spec["variant_of"])) + " · " + escape(str(spec.get("review","")))
        parts.append(f'<p><b>{escape(name)}</b> · {escape(", ".join(group["roles"]))} · '
                     f'alpha {escape(str(group["alpha"]))}{variant}</p>')
    if report.stamp:
        parts.append(f'<details><summary>Approval fingerprint</summary><code>{report.stamp}</code></details>')
    return "".join(parts) + "</section>"


def result(info):
    error = info["status"] == "Missing"
    color = "#ae2338" if error else "#304854"
    return (f'<p style="color:{color};overflow-wrap:anywhere"><b>Palette · {escape(info["status"])}</b>'
            f' · {escape(info["note"])}</p>')


def asset(info):
    if not info:
        return ""
    parts = [result(info)]
    if info.get("rejected"):
        parts.append('<div><strong style="color:#ae2338">Unapproved</strong> ' +
                     swatches(info["rejected"]) + "</div>")
    if info.get("counts"):
        parts.append(f'<details><summary>Visible colors · {escape(info["family"])}</summary>'
                     + swatches(info["counts"]) + "</details>")
    return "".join(parts) + '<a href="design-system.html#palettes">Review palette</a>'


def region(info, report, asset_id):
    if not info:
        return ""
    parts = ['<h3>Map palette</h3>']
    if "status" in info:
        parts.append(f'<strong>{escape(info["family"])}</strong>' + result(info))
        parts.append(swatches(report.groups.get(info["family"], {}).get("colors", [])))
    for name, entry in info["linked"].items():
        parts.append(f'<a href="asset-library.html#{asset_id(name)}">{escape(name)}</a> · '
                     + escape(entry["family"]) + result(entry))
    return "".join(parts) + '<a href="design-system.html#palettes">Roles and variants</a>'


def effect(info):
    if not info:
        return ""
    parts = ['<h3>Rendered colors</h3>', result(info)]
    for side in ("before","after"):
        if side in info:
            values = info[side]
            parts.append(f'<p>{side.title()} · {len(values)} visible colors · up to 12 most frequent</p>'
                         + swatches(dict(values.most_common(12))))
    if "before" in info and "after" in info:
        added = info["after"].keys() - info["before"].keys()
        parts.append(f'<p>{len(added)} new colors after shading · separate from source limits</p>')
    else:
        parts.append("<p>Inspect captures manually. Color counts require readable static PNGs and Pillow.</p>")
    return "".join(parts) + '<a href="design-system.html#palettes">Compare with source roles</a>'


def accessibility(report, badge):
    if not report or not report.checks:
        return ""
    parts = ['<section id="palette-contrast"><h2>Palette contrast and cues</h2>'
             '<p>Solid sRGB samples · test the final scene in motion. '
             '<a href="design-system.html#palettes">Design System</a></p>']
    if not report.pairs:
        parts.append("<p>Record critical pairs in palettes.json.</p>")
    for label, a, b, state, note, cue in report.pairs:
        parts.append(f'<div><b>{escape(label)}</b> · {badge(state)} '
                     f'<span style="display:inline-block;padding:.35em .7em;background:{b};color:{a}">Aa ◆</span>'
                     f'<p>{a} on {b} · {escape(note)} · Cue · {escape(cue)}</p></div>')
    return "".join(parts) + "</section>"
