"""Read project quality evidence once per dashboard. No commands or network."""
from collections import defaultdict
from decimal import Decimal
from html import escape
from pathlib import Path
import json
import re
from evidence import meaningful

CHECKS = {
    "loop": "Prove the decision, signal and retry in a playable build.",
    "recovery": "Rehearse the last verified launch or first clean recovery.",
    "routes": "Compare intended, alternate and recovery paths from one start.",
    "feel": "Check input, feedback and recovery timing.",
    "diagnosis": "Reproduce symptoms and verify the intervention.",
    "views": "Compare decision, contact, reverse, awkward and moving views.",
    "swap": "Verify behavior after replacing a proxy.",
    "capture": "Verify capture provenance and exported playback.",
    "costs": "Reconcile generation counts and charges.",
}
ROUTES = ("intended", "alternate", "recovery")
ORIGINS = ("Live gameplay", "Scripted gameplay")
MEDIA = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".apng", ".avif", ".mp4", ".mov", ".webm"}
VIDEO = {".mp4", ".mov", ".webm"}


def present(value):
    return meaningful(value)


def complete(obj, fields):
    return all(present(obj.get(key)) for key in fields.split())


def costs(jobs):
    totals = defaultdict(lambda: [Decimal(0), Decimal(0)])
    seen = set()
    for job in jobs:
        counts = [job.get(k) for k in ("count", "accepted", "rejected")]
        if (not present(job.get("model")) or any(type(n) is not int or n < 0 for n in counts)
                or not counts[0] or sum(counts[1:]) > counts[0]):
            raise ValueError("Check generation model and output counts")
        if job.get("kind") == "local":
            if any(k in job for k in ("amount", "currency", "state")):
                raise ValueError("Local generation cannot carry charges")
            continue
        if (job.get("kind") != "paid" or not complete(job, "id currency amount state")
                or job["id"] in seen or job["state"] not in ("confirmed", "reserved")
                or not re.fullmatch("[A-Z]{3}", job["currency"])
                or not re.fullmatch(r"[0-9]{1,12}(?:\.[0-9]{1,8})?", job["amount"])):
            raise ValueError("Invalid or duplicate paid generation record")
        seen.add(job["id"])
        totals[job["currency"]][job["state"] == "reserved"] += Decimal(job["amount"])
    return totals


def load(root):
    path = root / "quality.json"
    if path.is_symlink():
        raise ValueError("Use a local quality.json")
    data = json.loads(path.read_text(encoding="utf8")) if path.exists() else {}
    if not isinstance(data, dict):
        raise ValueError("Expected a quality record")
    for key in ("current", "previous", *ROUTES):
        if not isinstance(data.setdefault(key, {}), dict):
            raise ValueError(f"Invalid quality entry: {key}")
    for key in ("issues", "jobs"):
        values = data.setdefault(key, [])
        if not isinstance(values, list) or any(not isinstance(r, dict) for r in values):
            raise ValueError(f"Invalid quality list: {key}")
    for row in [*(data[k] for k in ROUTES), *data["issues"]]:
        paths = row.get("media", [])
        if not isinstance(paths, list):
            raise ValueError("Expected a list of evidence paths")
        for name in paths:
            if (not present(name) or "\x00" in name or Path(name).is_absolute()
                    or ".." in Path(name).parts or Path(name).suffix.lower() not in MEDIA):
                raise ValueError("Expected project-relative capture paths")
            path = root.parent.parent.resolve() / name
            if path.resolve() != path:
                raise ValueError("Use local evidence without symlinks")
    data["totals"] = costs(data["jobs"])
    return data


def has_capture(root, row):
    paths = row.get("media", [])
    if row.get("origin") not in ORIGINS or not paths:
        return False
    files = [root.parent.parent / p for p in paths]
    return (all(p.is_file() and p.stat().st_size for p in files)
            and (any(p.suffix.lower() in VIDEO for p in files) or len(set(files)) >= 2))


def rows(root, data, extra, evaluate):
    current, previous = data["current"], data["previous"]
    runs = [data[k] for k in ROUTES]
    issues, jobs = data["issues"], data["jobs"]
    required = {"loop", "recovery", "routes", "feel", "capture"}
    if jobs:
        required.add("costs")
    if issues:
        required.add("diagnosis")
    checks = {
        "loop": complete(current, "build launch controls result") and current.get("passed") is True,
        "recovery": (complete(previous, "build launch result") and previous.get("passed") is True
                     and previous["build"] != current.get("build")
                     if previous else present(data.get("first_relaunch"))),
        "routes": (complete(data, "start divergence") and all(
            complete(r, "input expected observed build") and r["build"] == current.get("build")
            and r.get("passed") is True for r in runs)),
        "capture": all(has_capture(root, r) and r.get("build") == current.get("build") for r in runs),
        "diagnosis": bool(issues) and all(complete(i, "build symptom cause change result")
            and i["build"] == current.get("build")
            and i.get("passed") is True and has_capture(root, i) for i in issues),
        "costs": bool(jobs) and all(j.get("state") != "reserved" and
            j["accepted"] + j["rejected"] == j["count"] for j in jobs),
    }
    for key, task in CHECKS.items():
        code = "quality." + key
        status, note = evaluate(root, extra.get(code, ("Missing", "")))
        if status == "N/A" and key in required:
            status, note = "Missing", "Applicable check. Record the result."
        if status == "Verified" and not checks.get(key, True):
            status, note = "Needs verification", "Check quality.json and supporting evidence."
        yield "Playable quality", code, task, status, note


def fields(row, keys):
    return "".join(f"<div><b>{k.replace('_', ' ').title()}</b> · {escape(row[k])}</div>"
                   for k in keys.split() if present(row.get(k)))


def panel(root, data, preview):
    def card(label, row, keys, comparison=False):
        state = "Passed" if row.get("passed") is True else "Failed" if row.get("passed") is False else "Unverified"
        paths = row.get("media", [])
        if comparison and len(paths) == 2:
            media = '<div class="compare">' + "".join(
                f"<div><b>{side}</b>{preview(root, path)}</div>"
                for side, path in zip(("Before", "After"), paths)) + "</div>"
        else:
            media = "".join(preview(root, name) for name in paths)
        return (f'<div class="row"><h3>{escape(label)} · {state}</h3>{fields(row, keys)}'
                + (f'<details><summary>Evidence</summary>{media}</details>' if media else "") + "</div>")

    html = ['<section id="playable-builds"><h2>Playable Builds</h2>']
    for key in ("current", "previous"):
        if key == "previous" and not data[key] and present(data.get("first_relaunch")):
            html.append(fields(data, "first_relaunch"))
            continue
        html.append(card(key.title(), data[key], "build revision launch controls restore result"))
    html.append('</section><section id="quality-review"><h2>Quality Review</h2>')
    if not data["issues"]:
        html.append("No issues recorded")
    for i, issue in enumerate(data["issues"], 1):
        html.append(card(f"Review {i}", issue, "build symptom cause change result origin", True))
    html.append('</section><section id="playtest-evidence"><h2>Playtest Evidence</h2>')
    html.append(fields(data, "start divergence"))
    for key in ROUTES:
        html.append(card(key.title(), data[key], "build input expected observed origin timestamp"))
    html.append('</section><section id="generation-costs"><h2>Generation Costs</h2>')
    if not data["jobs"]:
        html.append("No generation recorded")
    for currency, (paid, reserved) in sorted(data["totals"].items()):
        html.append(f"<p><b>{currency}</b> · Confirmed {paid} · Reserved {reserved}</p>")
    for j in data["jobs"]:
        html.append('<div class="row">' + fields(j, "model kind") +
                    f'Generated {j["count"]} · Accepted {j["accepted"]} · Rejected {j["rejected"]}'
                    + (fields(j, "id currency amount state") if j["kind"] == "paid" else "") + "</div>")
    return "".join(html) + '</section>'
