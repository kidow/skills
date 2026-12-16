"""Offline controls and support panels. Never inspect player profiles."""
from html import escape
import json
from pathlib import Path

SECTIONS = {
    "controls": ("Controls", ("context", "action", "device", "default", "trigger")),
    "compatibility": ("Compatibility", ("target", "feature", "status", "evidence", "notes")),
    "game-data": ("Game Data", ("target", "kind", "location", "sync", "recovery")),
    "player-guide": ("Player Guide", ("topic", "steps")),
    "known-issues": ("Known Issues", ("id", "target", "symptom", "status", "workaround")),
}
STATES = {"Verified", "Partial", "Failed", "Unsupported", "Unknown"}


def read_json(path):
    if path.is_symlink() or path.resolve() != path.absolute():
        raise ValueError(f"Linked support file: {path.name}")
    return json.loads(path.read_text(encoding="utf8"))


def clean(value, key):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"Expected nonempty text for {key}")
    return value.strip()


def rows_for(data, key, columns):
    rows = data.get(key, [])
    if not isinstance(rows, list):
        raise ValueError(f"Expected a list for {key}")
    for item in rows:
        if not isinstance(item, dict):
            raise ValueError(f"Invalid {key} row")
        row = {k: clean(item[k], k) for k in columns if k in item}
        required = set(columns) - {"notes", "evidence", "workaround", "recovery", "sync"}
        if required - row.keys():
            raise ValueError(f"Missing {key} fields: {sorted(required - row.keys())}")
        if key == "compatibility":
            if row["status"] not in STATES:
                raise ValueError("Invalid compatibility status")
            if row["status"] in ("Verified", "Partial", "Failed") and not row.get("evidence"):
                raise ValueError("Observed compatibility requires evidence")
            if row["status"] in ("Partial", "Unsupported") and not row.get("notes"):
                raise ValueError("Describe the limitation or exclusion")
        yield row


def table(columns, rows):
    titles = "".join(f'<th scope="col">{escape(k.title())}</th>' for k in columns)
    body = "".join("<tr>" + "".join(f"<td>{escape(r.get(k, 'Unknown'))}</td>"
                                    for k in columns) + "</tr>" for r in rows)
    return ('<div class="support-table" tabindex="0"><table><thead><tr>' + titles
            + "</tr></thead><tbody>" + body + "</tbody></table></div>")


STYLE = """
.support{margin:16px 0}.support-table{overflow:auto}
.support table{border-collapse:collapse;width:100%;font-size:14px}
.support th,.support td{text-align:left;vertical-align:top;border-bottom:1px solid #dce5e8;padding:10px;min-width:7em;white-space:pre-line}
.support th{background:#eef4f5;color:#254659}
.support summary{font-weight:650}
.support kbd{display:inline-block;padding:3px 9px;background:white;color:#075b50;border:1px solid #99b2b2;border-bottom-width:3px;border-radius:6px;font:600 14px system-ui}
.support .binding{display:flex;align-items:center;gap:8px;padding:6px 0;flex-wrap:wrap}
.support .binding span{flex:1;min-width:9em}
.support article{border-top:1px solid #dce5e8;padding:10px 0}
.support h3{font-size:16px;margin:0 0 6px}
.support p{white-space:pre-line}
@media print{.support-table{overflow:visible}.support th,.support td{min-width:0}.support article{break-inside:avoid}}
"""


def panels(root, fields):
    source = root / "player-support.json"
    recorded = source.exists() or source.is_symlink()
    data = read_json(source) if recorded else {}
    allowed = set(SECTIONS) | {"build", "bindings"}
    if not isinstance(data, dict) or set(data) - allowed:
        raise ValueError("Invalid player-support.json fields")
    build = clean(data.get("build"), "build") if recorded else "Not recorded"
    version = " · ".join(fields.get("Version", []))
    stale = not version or version != build
    if "bindings" in data:
        path = Path(clean(data["bindings"], "bindings"))
        if path.is_absolute() or path.drive or ".." in path.parts or path.suffix.lower() != ".json" or "controls" in data:
            raise ValueError("Use a single project-relative bindings JSON source")
        data["controls"] = read_json(root.resolve().parent.parent / path)
    nav, cards = [], []
    commands = []
    for key, (title, columns) in SECTIONS.items():
        rows = list(rows_for(data, key, columns))
        if not rows and key not in data and key != "player-guide":
            continue
        if key == "controls":
            commands = rows
            body = controls(rows) if rows else ""
        elif key == "player-guide":
            body = "".join(f'<article><h3>{escape(r["topic"])}</h3><p>{escape(r["steps"])}</p></article>'
                           for r in rows)
            if commands:
                body += "<h3>Default controls</h3>" + table(SECTIONS["controls"][1], commands)
            body = ('<p><strong>Internal preview · unpublished</strong></p>'
                    + (body or "<p>No guide content recorded yet.</p>"))
        else:
            if stale and key == "compatibility":
                for row in rows:
                    row["status"] = "Unknown"
            body = table(columns, rows) if rows else ""
        notice = '<p class="flag">Build mismatch or unknown version. Recheck before use.</p>' if recorded and stale else ""
        nav.append(f'<a href="#{key}">{title}</a>')
        cards.append(f'<section class="support" id="{key}"><h2>{title}</h2>'
                     f'<small>Recorded build · {escape(build)}</small>{notice}'
                     f'{body or "Not recorded"}<a href="#top">Back to top</a></section>')
    return "".join(nav), "".join(cards)


def controls(rows):
    groups = {}
    for row in rows:
        groups.setdefault((row["device"], row["context"]), []).append(row)
    blocks = []
    for (device, context), actions in groups.items():
        layout = device.lower()
        lines = []
        for row in actions:
            value = f'<kbd>{escape(row["default"])}</kbd>'
            lines.append(f'<div class="binding">{value}<span>{escape(row["action"])}'
                         f' · {escape(row["trigger"])}</span></div>')
        blocks.append(f'<article><h3>{escape(device)} · {escape(context)}</h3>'
                      + diagram(layout, actions) + "".join(lines) + "</article>")
    return '<p>Default controls by device and context</p><div class="grid">' + "".join(blocks) + "</div>"


def diagram(layout, actions):
    keys = {}
    for row in actions:
        for key in row["default"].split("+"):
            keys.setdefault(key.strip().upper(), []).append(row["action"])
    if "keyboard" in layout and ("qwerty" in layout or "azerty" in layout):
        rows = ["AZERTYUIOP", "QSDFGHJKLM", "WXCVBN"] if "azerty" in layout else ["QWERTYUIOP", "ASDFGHJKL", "ZXCVBNM"]
        boxes = [(c, 6 + i*29 + j*8, 3 + j*29, 26) for j, line in enumerate(rows) for i,c in enumerate(line)]
        boxes += [("Shift", 8, 90, 55), ("Space", 68, 90, 157), ("Ctrl", 230, 90, 50)]
    elif any(name in layout for name in ("xbox", "playstation", "switch", "steam deck")):
        ps = "playstation" in layout
        labels = ("Triangle", "Square", "Circle", "Cross") if ps else ("Y", "X", "B", "A")
        if "switch" in layout:
            labels = ("X", "Y", "A", "B")
        boxes = [(key, x, y, 57) for key,(x,y) in zip(labels, [(218,27),(186,56),(249,56),(218,85)])]
        boxes += [("LS", 18, 39, 33), ("RS", 130, 82, 33),
                  ("L1" if ps else "L" if "switch" in layout else "LB", 14, 1, 55),
                  ("R1" if ps else "R" if "switch" in layout else "RB", 222, 1, 55)]
    else:
        return ""
    parts = ['<svg viewBox="0 0 314 120" role="img" aria-label="Selected default buttons. Full list below.">']
    for key,x,y,w in boxes:
        names = keys.get(key.upper(), [])
        bg, fg = ("#075b50", "white") if names else ("#edf2f5", "#526575")
        label = escape(key + " " + ", ".join(names))
        parts.append(f'<g><title>{label}</title><rect x="{x}" y="{y}" width="{w}" height="24" rx="5" fill="{bg}"/>'
                     f'<text x="{x+w/2}" y="{y+16}" text-anchor="middle" font-size="11" fill="{fg}">{key}</text></g>')
    return "".join(parts) + "</svg><small>Partial layout · defaults only · full bindings below</small>"
