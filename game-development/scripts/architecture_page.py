"""Read-only architecture explorer. No project code runs on this page."""
from html import escape
from pathlib import Path
from urllib.parse import quote

import architecture
from map_page import asset_id

MARKER = "<!doctype html>\n<!-- game-development architecture v1 -->"


def link(key):
    return f'<a href="#system-{key}">{key}</a>'


def sequence(keys):
    return " · ".join(link(k) for k in keys)


def focus(report, badge):
    incoming = {k: [] for k in report.systems}
    outgoing = {k: [] for k in report.systems}
    for k, row in report.systems.items():
        if not row.valid:
            continue
        edges = [(dep,"Call") for dep in row.item.get("depends", [])]
        edges += [(target, escape(e["name"])) for e in row.item.get("events", []) for target in e["to"]]
        for target, label in edges:
            incoming[target].append(f'<li>{link(k)} · {label}</li>')
            outgoing[k].append(f'<li>{link(target)} · {label}</li>')
    if not any(outgoing.values()):
        return ""
    start = report.flow["change"][0]
    options, diagrams = [], []
    for k,row in report.systems.items():
        options.append(f'<option value="{k}" {"selected" if k==start else ""}>{k}</option>')
        diagrams.append(f'<div class="neighbors" data-focus="{k}" {"" if k==start else "hidden"}>'
                        f'<div><small>INCOMING</small><ul>{"".join(incoming[k]) or "<li>—</li>"}</ul></div>'
                        f'<div class="selected">{link(k)}{badge(row.status)}</div>'
                        f'<div><small>OUTGOING</small><ul>{"".join(outgoing[k]) or "<li>—</li>"}</ul></div></div>')
    return ('<label>Inspect system <select id="focus">' + "".join(options)
            + '</select></label><div aria-live="polite">' + "".join(diagrams) + '</div>')


def graph(report, badge):
    """An adjacency view avoids overlapping edges and keeps every relation keyboard accessible."""
    rows = []
    for k,row in report.systems.items():
        if not row.valid:
            continue
        deps = sequence(row.item.get("depends", []))
        events = "".join(f'<div>{escape(event["name"])} → {sequence(event["to"])}</div>'
                         for event in row.item.get("events", []))
        owners = escape(", ".join(row.item["owns"])) or "Stateless"
        rows.append(f'<tr><th scope="row">{link(k)}</th><td>{owners}</td>'
                    f'<td>{"→ " + deps if deps else "—"}</td><td>{events or "—"}</td></tr>')
    return ('<section><h2>System graph</h2><p>Follow a system to its implementation. '
            'Arrows go from caller to dependency or publisher to subscriber.</p>' + focus(report, badge) +
            '<div class="scroll"><table><thead><tr><th>System</th><th>Owns</th>'
            '<th>Calls</th><th>Publishes</th></tr></thead><tbody>' + "".join(rows) +
            '</tbody></table></div></section>')


def details(row):
    item = row.item
    parts = [f'<p>{escape(item["responsibility"])}</p>',
             '<p><b>Writes</b> · ' + (escape(", ".join(item["owns"])) or "Stateless") + '</p>']
    if item.get("depends"):
        parts.append("<p><b>Calls</b> · " + sequence(item["depends"]) + "</p>")
    if "machine" in item:
        m = item["machine"]
        parts.append(f'<h3>State machine · start in {escape(m["initial"])}</h3><ul>')
        for a, trigger, b in m["edges"]:
            parts.append(f'<li>{escape(a)} → {escape(b)} · {escape(trigger)}</li>')
        parts.append(f'</ul><p>Rejected transition · {escape(m["denied"])}</p>')
    for event in item.get("events", []):
        parts.append(f'<h3>Event · {escape(event["name"])} → {sequence(event["to"])}</h3>'
                     f'<p>{escape(event["delivery"])} · {escape(event["duplicate"])} · {escape(event["cleanup"])}</p>')
        if event["delivery"] == "queued":
            parts.append(f'<p>Overflow · {escape(event["overflow"])}</p>')
    for p in item.get("patterns", []):
        name = p["id"]
        parts.append(f'<h3>Pattern · <a href="https://gameprogrammingpatterns.com/{name}.html" '
                     f'rel="noreferrer" target="_blank">{name.replace("-", " ").title()} ↗</a></h3>'
                     f'<p>{escape(p["why"])}</p><p>Alternative · {escape(p["alternative"])}</p>')
    for group, keys in (("global",("why","reset")), ("pool",("reset","overflow"))):
        if group in item:
            parts.append(f'<h3>{group.title()} lifetime</h3>')
            parts.extend(f'<p>{key.title()} · {escape(item[group][key])}</p>' for key in keys)
    for metric in item.get("measurements", []):
        parts.append(f'<h3>{escape(metric["metric"])} · {escape(metric["scenario"])}</h3>'
                     f'<p>Before {metric["before"]} → after {metric["after"]} {escape(metric["unit"])}'
                     f' · {metric["goal"]} target {metric["target"]}</p>')
    for scope, approval in item.get("decisions", {}).items():
        parts.append(f'<p>Decision · {scope} · {escape(approval) if isinstance(approval,str) else "Pending"}</p>')
    refs = [f'<a href="algorithms.html#alg.{quote(name)}">Algorithm · {escape(name)}</a>'
            for name in item.get("algorithms", [])]
    refs.extend(f'<a href="asset-library.html#{asset_id(name)}">Asset · {escape(name)}</a>'
                for name in item.get("assets", []))
    if item.get("multiplayer"):
        refs.append('<a href="multiplayer.html#checks">Multiplayer checks</a>')
    if refs:
        parts.append('<p>' + ' · '.join(refs) + '</p>')
    for field in ("sources","tests","inputs"):
        files = [f'<a download href="../../{quote(name)}">{escape(name)}</a>'
                 for name in item.get(field, []) if name in row.files]
        if files:
            parts.append(f'<p>{field.title()} · {" · ".join(files)}</p>')
    if row.stamp:
        parts.append(f'<details><summary>Review fingerprint</summary><code>{row.stamp}</code></details>')
    return "".join(parts)


def render(report, style, badge):
    count = sum(r.status == "Verified" for r in report.systems.values())
    css = Path(__file__).with_suffix(".css").read_text(encoding="utf8")
    parts = [f"""{MARKER}
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Architecture</title><style>{style}{css}</style></head><body><main>
<nav><a href="dashboard.html#checklist">Checklist</a><a href="algorithms.html">Algorithms</a>
<a href="asset-library.html">Asset Library</a><a href="multiplayer.html">Multiplayer</a></nav>
<header><small>IMPLEMENTATION REVIEW</small><h1>Architecture</h1>
<p>Recorded from code and tests · refresh checks file changes without running the game.</p></header>"""]
    if report.error:
        parts.append(f'<section><h2>Core flow and ownership</h2>{badge("Missing")} '
                     f'{escape(report.error)}<p>Record input, validation, change, feedback and restart in '
                     'docs/game/architecture.json. One system is enough for a small game.</p></section>')
    else:
        parts.append('<section><h2>Core flow</h2><ol class="trace">')
        for stage,(k,action) in report.flow.items():
            parts.append(f'<li><small>{stage.upper()}</small>{link(k)}<span>{escape(action)}</span></li>')
        parts.append("</ol></section>")
        parts.append(graph(report, badge))
        parts.append(f'<div class="tools"><h2>Systems · {count} of {len(report.systems)} verified</h2>'
                     '<label><input type="checkbox" id="pending"> Show open only</label></div>')
        for k,row in report.systems.items():
            body = details(row) if row.valid else ""
            parts.append(f'<section id="system-{k}" data-verified="{int(row.status=="Verified")}">'
                         f'<h2>{k}</h2>{badge(row.status)} · {escape(row.note)}{body}</section>')
        parts.append("""<script>
const filter = document.getElementById("pending");
const chooser = document.getElementById("focus");
if(chooser) chooser.onchange=()=>{
  for(const panel of document.querySelectorAll("[data-focus]"))
    panel.hidden=panel.dataset.focus!==chooser.value;
};
function update(){
  for(const node of document.querySelectorAll("[data-verified]"))
    node.hidden=filter.checked && node.dataset.verified==="1";
}
filter.onchange=update;
document.addEventListener("click", event=>{
  if(event.target.closest('a[href^="#system-"]')) {filter.checked=false;update()}
});
window.addEventListener("hashchange",()=>{
  const node=document.getElementById(location.hash.slice(1));
  if(node && node.hidden){filter.checked=false;update();node.scrollIntoView()}
});
</script>""")
    return "".join(parts) + "</main></body></html>"
