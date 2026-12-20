"""Shared genre guidance and display-only scheduling for project reviews."""
from html import escape
from pathlib import Path
import re

from evidence import meaningful, read

GUIDE = Path(__file__).resolve().parents[1] / "references/workflow/genre-priorities.md"
STAGES = {
    "discovery": "Pick one decisive risk. Identify minimum cues and postpone polish.",
    "prototype": "Test one representative action with temporary roles and credible cues. Review before scaling.",
    "slice": "Apply approved art, layout and fonts. Verify tokens, shared components and gameplay parity.",
    "production": "Reuse components, register new consumers and recheck changed rules.",
    "release": "Verify every applicable rule and confirm the package excludes development fixtures.",
}


def genres(root):
    names = re.findall(r"^- Genre:[ \t]*(.*)$", read(root / "progress.md"), re.M)
    return dict.fromkeys(re.sub(r"[\s_]+", "-", g.strip().lower())
                         for g in re.split(r"[,/+]", ",".join(names)) if g.strip())


def defaults():
    return {cells[0]: cells[1:] for line in read(GUIDE).splitlines()
            if re.match(r"^\| [a-z]", line)
            for cells in [[part.strip() for part in line.strip("|").split("|")]]}


def selection(data):
    plan = data.get("priority")
    if not isinstance(plan, dict):
        return {}, None
    risk = next((r for r in data["risks"] if r["id"] == plan.get("risk") and r["state"] != "later"), None)
    return plan, risk


def checks(data):
    if not data:
        return
    plan, risk = selection(data)
    ready = (risk and plan.get("lead") in ("Systems", "Presentation", "Together")
             and all(meaningful(plan.get(k)) for k in ("system", "cues", "defer")))
    yield ("Early development", "priority.order", "Choose system and presentation scope for the critical risk",
           "Verified" if ready else "Missing",
           risk["why"] if ready else "Set priority lead, risk, system, cues and defer in discovery.json.")


def panel(root, data):
    if not data:
        return ""
    plan, risk = selection(data)
    catalog = defaults()
    phase = data["phase"]
    parts = [f'<h3>System and presentation · {phase.title()}</h3><p>{STAGES[phase]}</p>']
    for genre in genres(root):
        if genre in catalog:
            lead, test, cues, observe = map(escape, catalog[genre])
            parts.append(f'<p><b>{escape(genre)} · {lead}</b> · {test}<br>Include · {cues}<br>Observe · {observe}</p>')
        else:
            parts.append(f'<p>{escape(genre)} · Define the first test from the player promise.</p>')
    if risk:
        for label, value in (("Chosen approach", plan.get("lead")), ("Why", risk["why"]),
                             ("System", plan.get("system")), ("Cues", plan.get("cues")),
                             ("Test", risk["test"]), ("Signal", risk["signal"]), ("Defer", plan.get("defer"))):
            parts.append(f'<div><b>{label}</b> · {escape(value) if meaningful(value) else "Missing"}</div>')
    else:
        parts.append("<p>Choose one risk and record the project priority.</p>")
    parts.append("<details><summary>Design system milestones</summary>")
    parts.extend(f"<p>{stage.title()} · {text}</p>" for stage, text in STAGES.items())
    return "".join(parts) + "</details>"


def schedule(data, quality, standards, cards):
    """Build dashboard copies only. The release CLI always checks raw evidence."""
    if not data:
        return standards, cards
    digest = quality.get("current", {}).get("sha256")
    candidate = isinstance(digest, str) and bool(re.fullmatch("[a-f0-9]{64}", digest))
    early = data["phase"] in ("discovery", "prototype") and not candidate

    def later(status, note, package=False):
        if status in ("Verified", "N/A") or note.startswith(("Deviation", "Check design-system.json")):
            return status, note
        if early or (package and not candidate):
            return "Later", ("Release" if package else "Vertical slice") + " · " + note
        return status, note

    rules = [(area, rule, *later(status, note), stamp) for area, rule, status, note, stamp in standards]
    previews = [(item, stamp, [(key, task, *later(status, note, key == "showcase.package"))
                               for key, task, status, note in rows]) for item, stamp, rows in cards]
    return rules, previews
