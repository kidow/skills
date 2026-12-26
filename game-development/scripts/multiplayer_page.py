"""Standalone local session report. No service requests or player identifiers."""
from html import escape
from multiplayer import METRICS, PLANS

MARKER = "<!doctype html>\n<!-- game-development multiplayer v1 -->"
STYLE = """
a{color:#075b50}section{margin-bottom:16px}h3{font-size:16px;margin:0}
header{display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap}
header p{margin:0}.score{font-size:22px;font-weight:650}
.facts{display:flex;flex-wrap:wrap;gap:12px 28px;margin:10px 0}
.facts div{min-width:0}.facts b{display:block}.grid section{margin:0}
.audit{display:flex;gap:12px;justify-content:space-between;flex-wrap:wrap}
.check{display:grid;grid-template-columns:minmax(140px,22%) 1fr;gap:8px}
.check code{display:block;font-size:13px}#checks:has(#open:checked) .complete{display:none}
code{overflow-wrap:anywhere}details{margin:6px 0}
@media(max-width:620px){.check{grid-template-columns:1fr}}
"""


def facts(pairs):
    return '<div class="facts">' + "".join(
        f'<div><small>{escape(label)}</small><b>{escape(str(value))}</b></div>'
        for label, value in pairs) + "</div>"


def render(report, style, badge):
    data = report.scope
    parts = [f"""{MARKER}
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Multiplayer</title><style>{style}{STYLE}</style></head><body><main>
<nav><a href="dashboard.html">Project dashboard</a><a href="dashboard.html#checklist">All checks</a>
<a href="architecture.html">Architecture</a><a href="#checks">Multiplayer checks</a></nav>"""]
    active = [r for r in report.rows if r[3] not in ("N/A", "Later")]
    done = sum(r[3] == "Verified" for r in active)
    later = sum(r[3] == "Later" for r in report.rows)
    parts.append('<header><div><small>SESSION REVIEW</small><h1>Multiplayer</h1>')
    if data and data["play"] != "solo":
        low, high = data["players"]
        parts.append(f'<p>{data["play"].title()} · {low}–{high} players · '
                     + escape(" / ".join(data["modes"])) + "</p>")
    parts.append("</div>")
    if active:
        parts.append(f'<div><div class="score">{done} / {len(active)} verified</div>'
                     f'<progress value="{done}" max="{len(active)}" aria-label="Verified checks"></progress>'
                     f'<small>{len(active)-done} open · {later} later</small></div>')
    parts.append("</header>")
    if not data:
        parts.append('<p>Set play in docs/game/multiplayer.json. Choose solo, local, online or hybrid. '
                     'A network service alone does not establish multiplayer.</p>')
    elif data["play"] == "solo":
        parts.append(f'<p>Solo play · {escape(data["reason"])}</p>')
    else:
        if report.human_pending:
            parts.append('<p class="flag">Human playtest pending. Keep the core decision open.</p>')
        parts.append(facts([("Entry", data.get("entry", "Local seats")), ("Voice", data["voice"]),
                            ("Spectators", "On" if data["spectators"] else "Off"),
                            ("Steam", "On" if data["steam"] else "Off")]))
        parts.append('<div class="grid">')
        for _, key, title, status, note in report.rows:
            if key[3:] in PLANS:
                parts.append(f'<section><h2>{escape(title)}</h2>{escape(note)}</section>')
        parts.append('</div><section id="runs"><h2>Playtests and measurements</h2>')
        if not report.runs:
            parts.append("<p>No runs yet. Add a compact summary to multiplayer-tests.json.</p>")
        for run, stamp in report.runs:
            parts.append('<article class="row"><h3>' + escape(run["build"]) + ' · '
                         + escape(run["setup"]) + (' · Pass recorded' if run["passed"] else ' · Failed') + '</h3>')
            parts.append(facts([("Seats", run["players"]), ("Human players", run["humans"])]
                               + [(METRICS[k], v) for k, v in run.get("metrics", {}).items()]))
            for key in ("observed", "feedback", "balance", "conditions", "evidence"):
                if isinstance(run.get(key), str):
                    parts.append(f'<p><b>{key.title()}</b> · {escape(run[key])}</p>')
            for outcome in run.get("outcomes", []):
                starts = outcome["starts"]
                rates = [(title, f'{outcome[k]} / {starts} ({outcome[k] / starts:.1%})')
                         for k, title in (("wins", "Wins"), ("exits", "Early exits"))]
                parts.append(facts([("Role", outcome["role"]), *rates]))
            parts.append("<small>" + escape(", ".join(run["covers"])) + "</small>")
            if run["passed"] and stamp != run.get("reviewed"):
                parts.append(f'<details><summary>After checking the result, record this reviewed value</summary>'
                             f'<code>{stamp}</code></details>')
            parts.append("</article>")
        parts.append("</section>")
    parts.append('<section id="checks"><div class="audit"><h2>Multiplayer checks</h2>'
                 '<label><input id="open" type="checkbox"> Hide verified and excluded</label></div>')
    for _, key, title, status, note in report.rows:
        cls = " complete" if status in ("Verified", "N/A") else ""
        parts.append(f'<div class="row check{cls}"><div>{badge(status)}<code>{escape(key)}</code></div>'
                     f'<div>{escape(title)}<br><small>{escape(note)}</small></div></div>')
    return "".join(parts) + "</section></main></body></html>"
