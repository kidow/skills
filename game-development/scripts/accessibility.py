"""Game accessibility decisions shared by the dashboard and release checks."""
from html import escape
import json
import re

from evidence import assess, meaningful, read, version

MARKER = "<!doctype html>\n<!-- game-development accessibility v1 -->"
LEVELS = ("Basic", "Intermediate", "Advanced")
BASIC = {
    "Motor": {
        "pace": "Adjust the pace of time-sensitive actions",
        "haptics": "Reduce or disable vibration",
        "targets": "Reach adjacent controls accurately at the smallest size",
        "sensitivity": "Tune pointer and stick response",
        "navigation": "Reach all menus with the gameplay device",
        "simple": "Provide a manageable input sequence",
        "bindings": "Reassign actions and verify updated prompts"},
    "Cognitive": {
        "flicker": "Check flashing transitions and repeated patterns",
        "advance": "Read prompts without forced dismissal",
        "tutorial": "Practice actions with feedback",
        "language": "Understand instructions in plain language",
        "start": "Reach play without unnecessary menu layers"},
    "Vision": {
        "format": "Use predictable text layout",
        "type": "Read default text at the intended distance",
        "contrast": "Read the interface over changing backgrounds",
        "vr": "Evaluate VR locomotion and comfort",
        "fov": "Check default camera field of view",
        "color": "Recognize essential states without color"},
    "Hearing": {
        "readability": "Follow captions across speakers and busy scenes",
        "cues": "Respond to critical events while muted",
        "mix": "Adjust dialogue, effects and music independently",
        "subtitles": "Follow essential dialogue through text"},
    "Speech": {"microphone": "Complete required actions without speaking"},
    "General": {
        "feedback": "Find a way to report an access barrier",
        "persist": "Restore preferences on relaunch",
        "help": "Discover access features inside the game",
        "disclosure": "Compare public support information to verified play",
        "difficulty": "Check challenge choices and alternatives"}
}
CATALOG = {key: (area, "Basic", label) for area, tasks in BASIC.items() for key, label in tasks.items()}


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("Duplicate accessibility key: " + key)
        obj[key] = value
    return obj


def result(root, item, current, stale):
    if "blocker" in item:
        if not meaningful(item["blocker"]):
            return "Missing", "Describe the blocked task and setup"
        if "excluded" in item:
            return "Missing", "Resolve the gameplay blocker before release"
    decisions = item.get("decisions", {})
    if not isinstance(decisions, dict) or decisions.keys() - {"rules", "fairness", "cost"}:
        return "Missing", "Check owner decision categories"
    for topic, decision in decisions.items():
        if not meaningful(decision):
            return "Missing", "Await owner decision on " + topic
    if "excluded" in item:
        if meaningful(item["excluded"]) and not any(k in item for k in ("implemented", "claim", "passed", "evidence")):
            return "N/A", item["excluded"]
        return "Missing", "Resolve exclusion or record a specific reason"
    if item.get("implemented") is not True:
        if "blocker" in item:
            return "Missing", item["blocker"]
        return "Missing", "Resolve the barrier or explain exclusion"
    if item.get("passed") is False:
        return "Missing", "Fix the failed task and repeat it"
    if stale or not meaningful(current) or item.get("build") != current:
        return "Needs verification", "Check the current build"
    required = ("device", "input", "task", "observed", "evidence")
    if item.get("passed") is not True or not all(meaningful(item.get(k)) for k in required):
        return "Needs verification", "Record device, input, task, result and evidence"
    return assess(root, ("Verified", item["evidence"]))


def inspect(root, stale=False):
    try:
        data = json.loads(read(root / "accessibility.json") or "{}", object_pairs_hook=unique)
        if not isinstance(data, dict) or not isinstance(data.get("checks", {}), dict):
            raise ValueError("Expected accessibility checks keyed by ID")
        checks = data.get("checks", {})
        catalog = CATALOG.copy()
        for key, item in checks.items():
            if not isinstance(item, dict) or not re.fullmatch("[a-z][a-z0-9-]*", key):
                raise ValueError("Expected a lowercase check ID and object")
            if key not in CATALOG:
                area, level, label = (item.get(k) for k in ("area", "level", "label"))
                if not meaningful(area) or area not in BASIC or level not in LEVELS[1:] or not meaningful(label):
                    raise ValueError("Check area, level and label for " + key)
                catalog[key] = area, level, label
        current = version(root)
        for key in sorted(catalog, key=lambda k: "blocker" not in checks.get(k, {})):
            area, level, label = catalog[key]
            item = checks.get(key, {})
            status, note = result(root, item, current, stale)
            if "blocker" in item:
                label = ("Barrier resolved" if status == "Verified" else "Gameplay blocker") + " · " + label
            yield area, level, key, label, status, note, item
    except (OSError, ValueError, RecursionError) as error:
        yield "General", "Basic", "record", "Fix accessibility.json", "Missing", str(error), {}


def rows(root, stale):
    for area, level, key, label, status, note, _ in inspect(root, stale):
        yield "Accessibility · " + area, "access." + key, level + " · " + label, status, note


def render(root, stale, style, badge, palettes=None):
    import palette_page
    records = list(inspect(root, stale))
    overview, sections, claims, feedback = [], [], [], []
    for area in BASIC:
        group = [r for r in records if r[0] == area]
        total = sum(r[4] != "N/A" for r in group)
        passed = sum(r[4] == "Verified" for r in group)
        bar = f'<progress max="{total}" value="{passed}" aria-label="{area}"></progress>' if total else ""
        overview.append(f'<a href="#{area}">{area} {passed}/{total} verified · {len(group)-total} excluded {bar}</a>')
        parts = [f'<section id="{area}"><h2>{area}</h2>']
        for _, level, key, label, status, note, item in group:
            parts.append(f'<article data-level="{level}" data-status="{status}"><h3>{escape(label)}</h3>'
                         f'{badge(status)} · <a href="https://gameaccessibilityguidelines.com/{level.lower()}/">{level}</a>'
                         f' · <code>{key}</code><p>{escape(note)}</p>')
            for k in ("blocker", "build", "device", "input", "task", "observed", "player_test", "limitations"):
                if meaningful(item.get(k)):
                    parts.append(f'<div><strong>{k.replace("_"," ").title()}</strong> · {escape(item[k])}</div>')
            if status == "Verified" and meaningful(item.get("claim")):
                limits = item.get("limitations")
                text = item["claim"] + (" · " + limits if meaningful(limits) else "")
                claims.append(f'<li>{escape(item["device"])} · {escape(item["input"])} · {escape(text)}</li>')
            if meaningful(item.get("feedback")):
                feedback.append(f'<li>{key} · {escape(item["feedback"])}</li>')
            parts.append("</article>")
        sections.append("".join(parts) + "</section>")
    return f"""{MARKER}
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Accessibility</title><style>{style}
.areas{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:1rem}}
progress{{display:block;width:100%;accent-color:#07614e}}article{{padding-bottom:1rem;overflow-wrap:anywhere}}
select{{padding:.45rem}}:focus-visible{{outline:3px solid currentColor;outline-offset:3px}}
</style><body><main><nav><a href="dashboard.html#checklist">Checklist</a> · <a href="ui-inspector.html">UI Inspector</a> ·
<a href="shader-lab.html">Shader Lab</a> · <a href="design-system.html">Design System</a> ·
<a href="asset-library.html">Asset Library</a> · <a href="multiplayer.html">Multiplayer</a> ·
<a href="algorithms.html">Algorithms</a> · <a href="highlights.html">Highlights</a></nav>
<h1>Accessibility</h1><p>All registered checks · exclusions do not count as passes.</p>
<div class="areas">{"".join(overview)}</div>
{palette_page.accessibility(palettes, badge)}
<h2>Store draft</h2><p>Internal only. Confirm platform wording and limitations before publication.</p>
<ul>{"".join(claims) or "<li>No verified claims recorded.</li>"}</ul>
<h2>Feedback and follow-up</h2><ul>{"".join(feedback) or "<li>No reports recorded.</li>"}</ul>
<label>Level <select id="level"><option value="">All levels</option><option>Basic</option>
<option>Intermediate</option><option>Advanced</option></select></label>
<label>Status <select id="status"><option value="">All checks</option><option>Missing</option>
<option>Needs verification</option><option>Verified</option><option>N/A</option></select></label>
<output aria-live="polite"></output>{"".join(sections)}</main>
<script>
const filters = [...document.querySelectorAll('select')];
function filterChecks(){{
  let count=0;
  for(const row of document.querySelectorAll('article[data-level]')){{
    row.hidden=filters.some(f=>f.value && row.dataset[f.id]!==f.value);
    if(!row.hidden)count++;
  }}
  document.querySelector('output').textContent=count+' checks shown';
}}
filters.forEach(f=>f.onchange=filterChecks);filterChecks();
</script></body></html>"""
