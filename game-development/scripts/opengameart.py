"""Local provenance and comparison records. Never fetch remote assets."""
import hashlib
import json
import re
from html import escape

from evidence import meaningful, local_file, read


def valid_url(value):
    return isinstance(value, str) and re.fullmatch(
        r"https://(?:www\.)?opengameart\.org/content/[A-Za-z0-9_-]+/?", value)


def shortlist(root):
    raw = read(root / "asset-candidates.json")
    rows = json.loads(raw) if raw else []
    if not isinstance(rows, list):
        raise ValueError("Expected a list of OpenGameArt candidates")
    for row in rows:
        if (not isinstance(row, dict) or not valid_url(row.get("url"))
                or not all(meaningful(row.get(k)) for k in ("name", "reason"))):
            raise ValueError("Each candidate needs a name, OpenGameArt page and comparison reason")
    return rows


def snapshot(root, data):
    result = {"record": data, "files": {}}
    for key in ("original", "notice", "credits"):
        name = data.get(key)
        if not isinstance(name, str):
            continue
        path = local_file(root, name)
        if path:
            sha = hashlib.sha256()
            with path.open("rb") as stream:
                for part in iter(lambda: stream.read(65536), b""):
                    sha.update(part)
            result["files"][key] = sha.hexdigest()
    return result


def assess(root, entry, review, status):
    data = entry["oga"]
    if not isinstance(data, dict):
        raise ValueError("Expected an oga object")
    current = snapshot(root, data)
    missing = [k for k in ("author", "license", "checked", "credit", "changes", "style", "used_in")
               if not meaningful(data.get(k))]
    if not valid_url(data.get("url")):
        missing.append("submission URL")
    if data.get("commercial") is not True:
        missing.append("commercial use clearance")
    required = ["original", "notice"]
    if data.get("license") != "CC0-1.0":
        required.append("credits")
        if not meaningful(data.get("approval")):
            missing.append("owner approval reference")
        if not meaningful(data.get("obligations")):
            missing.append("license obligations")
    missing.extend(key for key in required if key not in current["files"])
    if missing:
        return "Missing", "Check " + ", ".join(missing)
    saved = review.get("snapshot", {})
    if status == "Verified" and (saved.get("oga") != current or
                                 saved.get("sha256") != snapshot(root, {"original": entry["source"]})["files"].get("original")):
        return "Needs verification", "Source or provenance changed. Repeat review."
    return status, "Check rights, style and in-game use." if status != "Verified" else "Reviewed"


def panel(root, data, preview, candidate=False):
    url = data.get("url")
    parts = ['<div class="oga">']
    if valid_url(url):
        parts.append(f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer">OpenGameArt source ↗</a>')
    if not candidate:
        label = {True: "Cleared", False: "Blocked"}.get(data.get("commercial")) if type(data.get("commercial")) is bool else "Unconfirmed"
        parts.append(f'<p>Commercial use · {label}</p>')
    for key in ("author", "license", "checked", "credit", "obligations", "approval", "changes", "style", "used_in"):
        if isinstance(data.get(key), str):
            parts.append(f'<div><b>{key.replace("_", " ").title()}</b> · {escape(data[key])}</div>')
    for key in ("original", "notice", "credits"):
        name = data.get(key)
        if isinstance(name, str) and local_file(root, name):
            parts.append(f'<div>{key.title()} · {escape(name)}</div>')
            if key == "original":
                parts.append(preview(root, name))
    return "".join(parts) + "</div>"


def candidates(root, preview):
    cards = []
    for row in shortlist(root):
        cards.append(f'<section data-status="Candidate" data-origin="Shortlist"><small>Comparison only</small>'
                     f'<h2>{escape(row["name"])}</h2><p>{escape(row["reason"])}</p>'
                     + panel(root, row, preview, True) + "</section>")
    if not cards:
        return ""
    return ('<div id="shortlist"><h2>OpenGameArt shortlist</h2><p>Excluded from required checks</p>'
            '<div class="grid">' + "".join(cards) + '</div></div>')
