"""Rank project assumptions and surface only the checks due at this stage."""
from html import escape
import json
import re
import genre_priority

from evidence import meaningful, read, assess

PHASES = ("discovery", "prototype", "slice", "production")
LEVELS = ("high", "low")
STATES = ("active", "blocked", "later", "resolved")
GROUP = "Early development"


def filled(row, keys):
    return all(meaningful(row.get(k)) for k in keys.split())


def load(root):
    path = root / "discovery.json"
    if not path.exists() and not path.is_symlink():
        return None
    data = json.loads(read(path))
    if not isinstance(data, dict) or data.get("phase") not in PHASES:
        raise ValueError("Set discovery.json phase to discovery, prototype, slice or production.")
    for key in ("risks", "prototypes", "units"):
        rows = data.setdefault(key, [])
        if not isinstance(rows, list) or any(not isinstance(r, dict) for r in rows):
            raise ValueError("Expected a discovery list for " + key)
    seen = set()
    for row in data["risks"]:
        key = row.get("id")
        if (not isinstance(key, str) or not re.fullmatch("[a-z0-9-]+", key) or key in seen
                or row.get("impact") not in LEVELS or row.get("uncertainty") not in LEVELS
                or row.get("state") not in STATES or not filled(row, "claim why")
                or (row["state"] != "later" and not filled(row, "test signal"))
                or (row["state"] in ("blocked", "later") and not filled(row, "reason"))):
            raise ValueError("Check risk ID, ratings, state, reason and test in discovery.json.")
        seen.add(key)
    if "override" in data and (not isinstance(data["override"], dict)
                              or not filled(data["override"], "action why signal")):
        raise ValueError("Supply an override action, why and signal.")
    if "scale" in data and data["scale"] not in ("small", "repeated"):
        raise ValueError("Choose small or repeated production scale.")
    if "verdict" in data and data["verdict"] not in ("advance", "iterate", "stop"):
        raise ValueError("Record the prototype verdict as advance, iterate or stop.")
    remaining = data.get("remaining", 0)
    if type(remaining) is not int or not 0 <= remaining <= 10**12:
        raise ValueError("Use a nonnegative remaining unit count.")
    for unit in data["units"]:
        hours = unit.get("hours")
        if type(hours) not in (int, float) or not 0 < hours <= 10**12:
            raise ValueError("Supply positive measured unit hours.")
    return data


def outcome(root, risk):
    if risk["state"] == "blocked":
        return "Missing", risk["reason"]
    if risk["state"] == "active":
        return "Planned", risk["test"] + " · " + risk["signal"]
    if not filled(risk, "observed decision evidence"):
        return "Needs verification", "Record the outcome, decision and proof."
    return assess(root, ("Verified", risk["evidence"]))


def ranked(data):
    return sorted(data["risks"], key=lambda r: (LEVELS.index(r["impact"]), LEVELS.index(r["uncertainty"])))


def proof(root, row, fields):
    return filled(row, fields + " evidence") and assess(root, ("Verified", row["evidence"]))[0] == "Verified"


def checks(root, data):
    if data is None:
        return
    def check(key, task, passed, hint):
        return GROUP, "discovery." + key, task, "Verified" if passed else "Missing", (
            "See discovery.json and the priority panel." if passed else hint)

    yield check("promise", "Define the experience and compare a relevant game.",
                filled(data, "experience research"), "Record the player promise and what the comparison changed.")
    yield check("risk", "Identify a decision-changing assumption.",
                any(r["state"] != "later" for r in data["risks"]), "Pick a concrete test and observable signal.")
    if "override" in data:
        yield GROUP, "discovery.override", data["override"]["action"], "In progress", data["override"]["signal"]
    for risk in ranked(data):
        if risk["state"] != "later":
            yield GROUP, "risk." + risk["id"], risk["claim"], *outcome(root, risk)
    if data["phase"] == "discovery":
        return
    variants = data["prototypes"]
    reviewed = (bool(variants) and all(proof(root, v, "name build observed") for v in variants)
                and filled(data, "feedback decision verdict"))
    yield check("prototype", "Test the loop and record the owner's response and decision.", reviewed,
                "Review the playable variants and explain which direction to keep, change or drop.")
    if data["phase"] == "prototype":
        return
    yield check("direction", "Confirm the tested direction before expanding production.",
                reviewed and data.get("verdict") == "advance",
                "Resolve the playtest finding and verify the accepted direction.")
    units = data["units"]
    yield check("slice", "Verify the representative packaged path at target quality.",
                bool(units) and proof(root, units[0], "name build target observed"),
                "Record the first target run, result, measured hours and evidence.")
    if data["phase"] == "slice":
        return
    valid = data.get("scale") == "small" and filled(data, "scale_reason")
    if data.get("scale") == "repeated":
        valid = (len(units) >= 2 and proof(root, units[1], "name build target observed")
                 and units[0].get("name") != units[1].get("name") and "remaining" in data)
    yield check("estimate", "Explain repeat cost, overhead, uncertainty and scope.",
                valid and bool(units) and proof(root, units[0], "name build target observed")
                and filled(data, "forecast"),
                "Use the first finished unit for a small game or compare two distinct units for repeat work.")


def value(row, key):
    v = row.get(key)
    return escape(v) if isinstance(v, str) and v.strip() else "Not recorded"


def focus(root, data, fields):
    """A recommendation, never an automatic stage transition."""
    if data is None:
        action = next(iter(fields["Next"]), "") if "Next" in fields else ""
        return escape(action) if meaningful(action) else "Identify the player experience and its biggest uncertainty."
    if "override" in data:
        row = data["override"]
        return f'<b>{value(row, "action")}</b><p>{value(row, "why")}</p>Check · {value(row, "signal")}'
    if not filled(data, "experience"):
        return "Agree on one player experience before choosing a test."
    if data.get("verdict") == "stop":
        return "Hold expansion. Review the direction with the owner · " + value(data, "decision")
    if data.get("verdict") == "iterate":
        return "Revise the prototype and retest · " + value(data, "decision")
    for row in ranked(data):
        if row["state"] in ("later", "blocked") or outcome(root, row)[0] == "Verified":
            continue
        verb = "Recheck" if row["state"] == "resolved" else "Try"
        return (f'<b>{verb} · {value(row, "test")}</b><p>Why now · {value(row, "why")}</p>'
                f'Watch for · {value(row, "signal")}')
    blocked = next((r for r in ranked(data) if r["state"] == "blocked"), None)
    if blocked:
        return "Resolve blocker · " + value(blocked, "reason")
    for _, _, task, status, hint in checks(root, data):
        if status != "Verified":
            return escape(task + " " + hint)
    action = next(iter(fields.get("Next", [])), "")
    return escape(action) if meaningful(action) else "Review the milestone evidence and agreed next step before advancing."


def panel(root, data, fields, human_pending=False):
    title = '<section id="priority"><h2>What to build next</h2>'
    lead = focus(root, data, fields)
    if human_pending:
        notice = '<p class="flag"><a href="multiplayer.html#checks">Play together</a> before confirming the core experience.</p>'
        lead = notice if data and data.get("verdict") == "advance" and "override" not in data else lead + notice
    if data is None:
        return title + lead + "</section>"
    due = [task for _, _, task, status, _ in (*checks(root, data), *genre_priority.checks(data))
           if status != "Verified"]
    parts = [title, lead, genre_priority.panel(root, data), f'<details><summary>Current checks · {len(due)} open</summary>',
             "".join(f'<p>{escape(task)}</p>' for task in due),
             '<small>Early development only. The full checklist covers the whole game.</small></details>',
             '<details><summary>Core experience and risk matrix</summary>', value(data, "experience"),
             '<p>Comparable games · ' + value(data, "research") + '</p>',
             '<h3>Critical assumptions · Risk matrix</h3>',
             '<table><thead><tr><th>Impact</th><th>High uncertainty</th><th>Low uncertainty</th></tr></thead><tbody>']
    for impact in LEVELS:
        parts.append(f'<tr><th scope="row">{impact.title()}</th>')
        for uncertainty in LEVELS:
            ids = [r["id"] for r in data["risks"] if r["impact"] == impact and r["uncertainty"] == uncertainty]
            parts.append('<td>' + (", ".join(ids) or "—") + '</td>')
        parts.append("</tr>")
    parts.append("</tbody></table>")
    for row in ranked(data):
        state = row["state"]
        if state == "resolved" and outcome(root, row)[0] != "Verified":
            state = "recheck"
        parts.append(f'<div class="row"><b>{row["id"]} · {state.title()} · {value(row, "claim")}</b>'
                     f'<div>Impact {row["impact"]} · Uncertainty {row["uncertainty"]}</div>'
                     f'<div>{value(row, "why")}</div>')
        if state in ("active", "blocked", "recheck"):
            parts.append(f'<p>{value(row, "test")} · {value(row, "signal")}</p>')
        if state in ("later", "blocked"):
            parts.append('<p>' + value(row, "reason") + '</p>')
        parts.append("</div>")
    parts.append('</details><details><summary>Prototype lab and decision history</summary>')
    for variant in data["prototypes"]:
        parts.append(f'<p>{value(variant, "name")} · {value(variant, "build")} · {value(variant, "observed")}</p>')
    parts.append(f'<p>Owner feedback · {value(data, "feedback")}</p><h3>Decision history</h3>')
    for row in data["risks"]:
        if row["state"] == "resolved":
            parts.append(f'<p>{row["id"]} · {value(row, "observed")} → {value(row, "decision")}</p>')
    parts.append(f'<p>Prototype decision · {value(data, "verdict")} · {value(data, "decision")}</p>')
    parts.append("</details>")
    if data["phase"] in ("slice", "production"):
        parts.append('<details><summary>Vertical slice and production estimate</summary>')
        units = data["units"]
        for unit in units:
            parts.append(f'<p>{value(unit, "name")} · {unit["hours"]} h · {value(unit, "target")} · '
                         f'{value(unit, "observed")}</p>')
        if (data.get("scale") == "repeated" and len(units) >= 2 and "remaining" in data
                and units[0].get("name") != units[1].get("name")
                and all(proof(root, u, "name build target observed") for u in units[:2])):
            rate = units[1]["hours"]
            count = data["remaining"]
            parts.append(f'<p>Remaining comparable work · {count} × {rate} h = {count * rate:g} h '
                         '(before integration, QA and external lead times)</p>')
        parts.append('<p>' + value(data, "forecast") + '</p>')
        parts.append("</details>")
    return "".join(parts) + '</section>'
