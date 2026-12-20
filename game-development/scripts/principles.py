"""Project-specific design experiments with sources from the local skill."""
from html import escape
import json
from pathlib import Path
import re

from evidence import meaningful, read

GUIDES = Path(__file__).resolve().parents[1] / "references/principles"
FIELDS = ("situation", "experiment", "signal")
OUTCOMES = {"keep", "revise", "drop"}


def source(slug):
    if not isinstance(slug, str) or not re.fullmatch("[a-z-]+", slug):
        raise ValueError("Invalid principle ID")
    parts = read(GUIDES / (slug + ".md")).split("\n\n", 5)
    link = re.fullmatch(r"\[([^]]+)\]\((https://[^ )]+)\)", parts[3]) if len(parts) == 6 else None
    if not link or not parts[2].startswith("> "):
        raise ValueError("Unknown or incomplete principle guide · " + slug)
    return parts[0][2:], parts[1], parts[2][2:], *link.groups()


def load(root):
    body = read(root / "principles.json")
    data = json.loads(body) if body else []
    if not isinstance(data, list):
        raise ValueError("Expected a list in principles.json")
    seen = set()
    for item in data:
        if (not isinstance(item, dict) or not isinstance(item.get("id"), str)
                or not re.fullmatch("[a-z0-9-]+", item["id"]) or item["id"] in seen
                or item.get("state") not in ("proposed", "committed")
                or not all(meaningful(item.get(key)) for key in FIELDS)):
            raise ValueError("Check experiment ID, state, situation, experiment and signal in principles.json")
        seen.add(item["id"])
        item["_source"] = source(item.get("principle"))
    return data


def checks(root, items, evaluate):
    for item in items:
        if item["state"] == "proposed":
            continue
        status, note = "Missing", "Run the experiment and record the observation and decision."
        if item.get("decision") in OUTCOMES and all(meaningful(item.get(key)) for key in
                ("build", "observed", "reason", "evidence")):
            status, note = evaluate(root, ("Verified", item["evidence"]))
            if status == "Verified":
                note = f'{item["build"]} · {item["observed"]} · {item["decision"]} · {item["reason"]} · {note}'
        elif meaningful(item.get("observed")):
            status, note = "Needs verification", "Record the tested build, evidence, decision and reason."
        yield ("Design experiments", "principle." + item["id"], item["experiment"], status, note)


def panel(items, rows, badge):
    results = {k: (s, n) for group, k, _, s, n in rows if group == "Design experiments"}
    html = ['<section id="principles"><h2>Design principles and experiments</h2>']
    if not items:
        html.append("<p>No experiments selected. Start with an unresolved player decision.</p>")
    for item in items:
        title, who, quote, label, url = item["_source"]
        result = results.get("principle." + item["id"])
        state = (badge(result[0]) + " " + escape(result[1]) if result else
                 "<small>Proposal · outside checklist totals</small>")
        html.append(f'<article class="row"><h3>{escape(title)} · {escape(item["id"])}</h3>'
                    f'<p>{escape(item["situation"])}</p><p><b>Try</b> · {escape(item["experiment"])}</p>'
                    f'<p><b>Watch for</b> · {escape(item["signal"])}</p><p>{state}</p>'
                    f'<details><summary>Inspiration · {escape(who)}</summary>'
                    f'<blockquote>{escape(quote)}</blockquote>'
                    f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer">{escape(label)}</a>'
                    '</details></article>')
    return "".join(html) + "</section>"
