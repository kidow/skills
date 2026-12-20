"""Index project-owned development scenes without running the game."""
from html import escape
import hashlib
import json
import re

from evidence import local_file, meaningful, read
import readiness


TESTS = {
    "implementation": "Same production implementation and registered consumers",
    "states": "States, transitions, interruptions and reset",
    "layout": "Supported sizes and localized text",
    "input": "Supported devices, focus and cancellation",
    "access": "Accessibility settings and alternate cues",
    "parity": "Gameplay comparison against approved design rules",
}


def source_hash(root, name):
    path = local_file(root, name)
    if not path:
        raise ValueError("Check project file " + name)
    sha = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(1048576), b""):
            sha.update(block)
    return sha.hexdigest()


def validate(entry):
    if not isinstance(entry, dict) or not isinstance(entry.get("id"), str) or not re.fullmatch(
            "[a-z][a-z0-9-]*", entry["id"]):
        raise ValueError("Expected a lowercase component id")
    for key in ("sources", "uses", "states", "rules"):
        values = entry.get(key)
        if not isinstance(values, list) or not values or not all(map(meaningful, values)):
            raise ValueError(f"Check {entry['id']} {key}")
    if not meaningful(entry.get("entry")):
        raise ValueError("Specify a development URL or scene")


def active(root, data, standards, quality, answers, evaluate, stale):
    components = data.get("components")
    if not isinstance(components, list) or not components:
        raise ValueError("Register shared components")
    rules = {rule["id"]: (status, stamp) for _, rule, status, _, stamp in standards if rule}
    hashes, ids, cards = {}, set(), []
    for component in components:
        validate(component)
        name = component["id"]
        if name in ids:
            raise ValueError("Duplicate component " + name)
        ids.add(name)
        paths = component["sources"]
        problem = ""
        for path in paths:
            if path not in hashes:
                try:
                    hashes[path] = source_hash(root, path)
                except (ValueError, OSError):
                    problem = "Check source " + path
        refs = {key: rules.get(key, ("Missing", "")) for key in component["rules"]}
        stamp = readiness.fingerprint([component, [hashes.get(path) for path in paths], refs])
        rows = []
        for test, title in TESTS.items():
            key = f"showcase.{name}.{test}"
            issue = problem
            if test == "parity" and any(status != "Verified" for status, _ in refs.values()):
                issue = "Review linked design rules"
            if stale:
                issue = "Refresh project evidence"
            answer = answers.get(key, ("Missing", ""))
            rows.append((key, title, *readiness.checked(root, answer, evaluate, stamp, issue)))
        cards.append((component, stamp, rows))
    digest = quality.get("current", {}).get("sha256")
    valid = isinstance(digest, str) and re.fullmatch("[a-f0-9]{64}", digest)
    key = "showcase.package"
    result = readiness.checked(root, answers.get(key, ("Missing", "")), evaluate,
                               digest if valid else "", "" if valid and not stale else "Check current package SHA256")
    cards.append(({}, digest if valid else "", [(key, "Development entries and fixtures excluded", *result)]))
    return cards


def inspect(root, standards, quality, answers, evaluate, stale=False):
    try:
        data = json.loads(read(root / "showcase.json") or "{}")
        if not isinstance(data, dict):
            raise ValueError("Expected an object")
        if data.get("mode") == "shared":
            return active(root, data, standards, quality, answers, evaluate, stale)
        if data.get("mode") == "excluded" and meaningful(data.get("reason")) and not data.get("components"):
            return [({}, "", [("showcase.scope", "No shared elements", "N/A", data["reason"])])]
        raise ValueError("Register shared UI and effects or explain why none exist.")
    except (ValueError, OSError, RuntimeError) as exc:
        return [({}, "", [("showcase.scope", "Check showcase.json", "Missing", str(exc))])]


def checks(cards):
    for _, _, rows in cards:
        for row in rows:
            yield "Component showcase", *row


def render(cards, launch):
    total = sum(len(rows) for _, _, rows in cards)
    pending = sum(row[3] not in ("Verified", "N/A", "Later") for row in checks(cards))
    later = sum(row[3] == "Later" for row in checks(cards))
    parts = ['<section id="showcase"><h2>Component showcase</h2>',
             f'<p>{pending} open · {later} later · {total} checks</p>',
             '<p>Development builds only. Start the game locally or open the named scene in your editor.</p>']
    for component, stamp, rows in cards:
        done = all(row[2] in ("Verified", "N/A", "Later") for row in rows)
        parts.append(f'<article data-reviewed="{"yes" if done else "no"}">')
        if component:
            parts.append(f'<h3>{escape(component["id"])}</h3>' + launch("component", [component["entry"]]))
            for field in ("sources", "uses", "states", "rules"):
                parts.append(f'<div>{field.title()} · {escape(", ".join(component[field]))}</div>')
        for key, title, status, note in rows:
            parts.append(f'<div><b class="tag" data-state="{escape(status)}">{escape(status)}</b> {escape(title)} '
                         f'<code>{escape(key)}</code> {escape(note)}</div>')
        if stamp and not done:
            parts.append(f'<p>After testing · <code>@input:{stamp}</code></p>')
        parts.append("</article>")
    return "".join(parts) + "</section>"
