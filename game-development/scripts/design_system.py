"""Offline game design standards, local specimens and consistency audit."""
from html import escape
from pathlib import Path
from urllib.parse import quote
import hashlib
import json
import re

from evidence import local_file, meaningful, read

MARKER = "<!doctype html>\n<!-- game-development design system v1 -->"
AREAS = {"foundations": "Foundations", "components": "UI components", "art": "Art direction",
         "motion": "Motion", "vfx": "VFX", "audio": "Audio", "writing": "UX writing"}
KINDS = ("color", "spacing", "font", "button", "meter", "cooldown", "token", "sample")
STATES = ("default", "focused", "pressed", "selected", "disabled", "locked", "pending", "error")


def specimen(rule):
    kind = rule.get("kind")
    name = escape(rule["id"])
    if kind == "button":
        states = "".join(f"<option>{s}</option>" for s in rule["states"])
        content = (f'<button type="button" data-label="{name}">{name}</button>'
                   f'<select aria-label="{name} state">{states}</select>')
        cls = "states"
    elif kind == "meter":
        content = (f'<input type="range" min="0" max="100" value="65" aria-label="{name} level">'
                   f'<output>65%</output><progress value="65" max="100" aria-label="{name}"></progress>')
        cls = "meter"
    elif kind == "cooldown":
        content = (f'<button type="button">Replay {name}</button><output>Ready</output>'
                   f'<progress value="0" max="1" aria-label="{name}"></progress>')
        cls = "cooldown"
    else:
        return ""
    ms = rule.get("ms", 0) if kind == "cooldown" else 0
    return (f'<div class="specimen {cls}" data-ms="{ms}">'
            f'<small>Interaction demo · inspect the game captures below</small>{content}</div>')


def comparison(root, rule, side, preview):
    label = "Reference" if side == "reference" else "Current implementation"
    value = rule.get(side, "")
    kind = rule["kind"]
    html = f'<div><small>{label}</small>'
    if kind == "color" and re.fullmatch("#[a-fA-F0-9]{6}([a-fA-F0-9]{2})?", value):
        html += f'<div class="swatch" style="background-color:{value}"></div>'
    elif kind == "spacing" and re.fullmatch(r"[0-9]{1,4}px", value):
        html += f'<div class="spacing" style="width:{value}"></div>'
    elif kind == "font" and value and local_file(root, value):
        file = "../../" + quote(value)
        html += (f'<p class="font-sample" id="{rule["id"]}-{side}" data-file="{file}">'
                 f'{escape(rule["text"])}</p>')
    html += escape(value or "Not recorded")
    if side + "_media" in rule:
        html += preview(root, rule[side + "_media"])
    return html + "</div>"


def validate(rule):
    if not isinstance(rule, dict):
        raise ValueError("Expected a rule object")
    for key, value in rule.items():
        if key not in ("states", "ms") and not isinstance(value, str):
            raise ValueError(f"Expected text for {key}")
    if (not re.fullmatch("[a-z][a-z0-9.-]*", rule.get("id", ""))
            or rule.get("area") not in AREAS or rule.get("kind") not in KINDS):
        raise ValueError("Check rule id, area and kind")
    kind = rule["kind"]
    states = rule.get("states")
    if kind == "button" and (not isinstance(states, list) or not states
                             or any(s not in STATES for s in states)):
        raise ValueError("Invalid button states")
    if kind == "cooldown" and (type(rule.get("ms")) is not int or not 1 <= rule["ms"] <= 60000):
        raise ValueError("Expected cooldown duration in milliseconds (1–60000)")
    if kind == "font" and not meaningful(rule.get("text")):
        raise ValueError("Provide font sample text")


def audit(root, rule, approval, stale, items, hashes):
    def digest(name):
        if name not in hashes:
            path = local_file(root, name)
            if not path:
                return None
            sha = hashlib.sha256()
            with path.open("rb") as stream:
                for block in iter(lambda: stream.read(1048576), b""):
                    sha.update(block)
            hashes[name] = sha.hexdigest()
        return hashes[name]

    fields = ["reference", "current", "use"]
    if any(not rule.get(k, "").strip() for k in fields):
        return "Missing", "Record reference, current implementation and use.", ""
    files = ["evidence"] + [k for k in ("reference_media", "current_media", "asset") if k in rule]
    if rule["kind"] == "font":
        files += ["reference", "current"]
    if rule["kind"] in ("color", "spacing"):
        pattern = r"#[0-9a-fA-F]{6}([0-9a-fA-F]{2})?" if rule["kind"] == "color" else r"[0-9]{1,4}px"
        if any(not re.fullmatch(pattern, rule[k]) for k in fields[:2]):
            return "Missing", "Expected hex colors or integer pixel spacing.", ""
    actual = {k: digest(rule.get(k, "")) for k in files}
    if "asset" in rule:
        item = items.get(rule["asset"], {})
        if (not isinstance(item, dict) or item.get("status") != "Verified"
                or not isinstance(item.get("snapshot"), dict)
                or item["snapshot"].get("sha256") != actual["asset"]):
            return "Needs verification", "Recheck the linked Asset Library item.", ""
    mismatch = rule.get("result") == "different"
    if rule["kind"] in ("color", "spacing", "font", "token"):
        mismatch |= rule["reference"] != rule["current"]
    exception = meaningful(rule.get("exception")) and meaningful(rule.get("reason"))
    if mismatch and not exception:
        return "Missing", "Deviation · fix or record owner approval and reason.", ""
    if not approval:
        return "In progress", "Temporary baseline", ""
    if (not all(actual.values()) or not meaningful(rule.get("observed"))
            or rule.get("result") not in ("match", "different") or stale):
        return "Needs verification", "Check runtime evidence, observation and result.", ""
    record = {k: v for k, v in rule.items() if k != "reviewed"}
    payload = json.dumps([approval, record, actual], sort_keys=True).encode()
    stamp = hashlib.sha256(payload).hexdigest()
    if stamp != rule.get("reviewed"):
        return "Needs verification", "Review this version in game.", stamp
    return "Verified", "Approved exception" if mismatch else rule["observed"], stamp


def inspect(root, stale=False):
    path = root / "design-system.json"
    if not path.exists() and not path.is_symlink():
        return [("record", None, "Missing", "Start a temporary design-system.json in docs/game.", "")]
    try:
        data = json.loads(read(path))
        if not isinstance(data, dict) or data.get("phase") not in ("temporary", "approved"):
            raise ValueError("Choose temporary or approved phase")
        approval = data.get("approval") if data["phase"] == "approved" else ""
        if not meaningful(approval):
            approval = ""
        rules, excluded = data.get("rules", []), data.get("excluded", {})
        if not isinstance(rules, list) or not isinstance(excluded, dict) or excluded.keys() - AREAS.keys():
            raise ValueError("Check rules and excluded areas")
        entries, hashes, ids = [], {}, set()
        if rules:
            entries.append(("record", None, "Verified" if approval else "In progress",
                            approval or "Temporary · collect existing approvals.", ""))
        items = {}
        for rule in rules:
            validate(rule)
            if rule["id"] in ids or rule["area"] in excluded:
                raise ValueError("Duplicate id or rule in excluded area")
            ids.add(rule["id"])
        if any("asset" in rule for rule in rules):
            reviews = json.loads(read(root / "review.json") or "{}")
            items = reviews.get("items", {}) if isinstance(reviews, dict) else {}
            if not isinstance(items, dict):
                raise ValueError("Invalid asset reviews")
        for area, title in AREAS.items():
            subset = [r for r in rules if r["area"] == area]
            if not subset:
                reason = excluded.get(area)
                status = "N/A" if meaningful(reason) else "Missing"
                entries.append((area, None, status, reason if status == "N/A" else "Add rules or explain exclusion.", ""))
            for rule in subset:
                entries.append((area, rule, *audit(root, rule, approval, stale, items, hashes)))
        return entries
    except (ValueError, OSError, RuntimeError) as exc:
        return [("record", None, "Missing", f"Check design-system.json · {exc}", "")]


def checks(entries):
    for area, rule, status, note, _ in entries:
        title = AREAS.get(area, "Record")
        key = area + "." + rule["id"] if rule else area
        yield "Design System", "design." + key, title + (" · " + rule.get("use", "") if rule else ""), status, note


def render(root, entries, style, preview, showcase_html=""):
    css = Path(__file__).with_suffix(".css").read_text(encoding="utf8")
    js = Path(__file__).with_suffix(".js").read_text(encoding="utf8")
    pending = sum(row[2] not in ("Verified", "N/A", "Later") for row in entries)
    later = sum(row[2] == "Later" for row in entries)
    parts = [f"""{MARKER}
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Design System</title><style>{style}{css}</style><body><main>
<nav><a href="dashboard.html#checklist">Development checklist</a> · <a href="asset-library.html">Asset Library</a></nav>
<header><small>Project standards</small><h1>Design System</h1></header>
<div class="audit">Design rules · {pending} open · {later} later · {len(entries)} checks
<label><input type="checkbox" id="only-open"> Open only</label></div>"""]
    parts.append(showcase_html)
    for area, title in {"record": "Baseline", **AREAS}.items():
        rows = [row for row in entries if row[0] == area]
        if not rows:
            continue
        done = "yes" if all(row[2] in ("Verified", "N/A", "Later") for row in rows) else "no"
        parts.append(f'<section data-reviewed="{done}"><h2>{title}</h2>')
        for _, rule, status, note, stamp in rows:
            passed = "yes" if status in ("Verified", "N/A", "Later") else "no"
            parts.append(f'<article data-reviewed="{passed}"><div class="tag" data-state="{status}">{status} · {escape(note)}</div>')
            if rule:
                parts.append(f'<h3 id="rule-{escape(rule["id"])}">{escape(rule["id"])}</h3>{escape(rule.get("use", ""))}' + specimen(rule))
                parts.append('<div class="pair">' + "".join(comparison(root, rule, side, preview)
                             for side in ("reference", "current")) + "</div>")
                for key in ("observed", "result", "asset", "evidence", "exception", "reason"):
                    if rule.get(key):
                        parts.append(f'<div>{key.title()} · {escape(rule[key])}</div>')
                if stamp and passed == "no":
                    parts.append(f'<p>After runtime review · <code>{stamp}</code></p>')
            parts.append("</article>")
        parts.append("</section>")
    return "".join(parts) + f"</main><script>{js}</script></body></html>"
