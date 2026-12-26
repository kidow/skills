"""Shared icon review and local, image-only previews."""
from collections import Counter
from html import escape
from urllib.parse import quote
import hashlib
import re

from evidence import meaningful, local_file
import design_system
import asset_sources


def prepare(root, entries, stale):
    icons = [e for e in entries if e["category"] == "Icons"]
    if not icons:
        return
    rules = {rule["id"]: (rule, status) for area, rule, status, _, _ in design_system.inspect(root, stale)
             if area == "components" and rule}
    ids = Counter()
    images = Counter()
    for entry in icons:
        icon = entry.setdefault("icon", {})
        if not isinstance(icon, dict) or not isinstance(icon.get("states", {}), dict):
            raise ValueError("Expected an icon object with named state paths")
        for key in ("id", "purpose", "rule", "used_in", "observed", "parent"):
            if key in icon and not isinstance(icon[key], str):
                raise ValueError("Expected icon text: " + key)
        ids[icon.get("id")] += 1
        paths = {**icon.get("states", {}), "default": entry["source"]}
        hashes = {}
        for name, path in paths.items():
            if not meaningful(name) or not isinstance(path, str):
                raise ValueError("Expected an icon state label and local path")
            file = local_file(root, path)
            if file:
                hashes[name] = hashlib.sha256(file.read_bytes()).hexdigest()
        images[hashes.get("default")] += 1
        entry["icon_snapshot"] = dict(record=icon, images=hashes)
    for entry in icons:
        icon = entry["icon"]
        snap = entry["icon_snapshot"]
        problems = []
        rule, status = rules.get(icon.get("rule"), ({}, "Missing"))
        snap["rule"] = rule.get("reviewed")
        if status != "Verified":
            problems.append("Check the shared icon rule in Design System")
        for key in ("id", "purpose", "used_in", "observed"):
            if not meaningful(icon.get(key)):
                problems.append("Record " + key)
        if ids[icon.get("id")] > 1:
            problems.append("Duplicate icon ID")
        if images[snap["images"].get("default")] > 1:
            problems.append("Duplicate artwork · reuse one source")
        states = icon.get("states", {})
        if "default" in states or set(states) - snap["images"].keys():
            problems.append("Check state files and reserve default for the source")
        if asset_sources.provider(entry.get("provenance", {})) == "Game-icons.net":
            data = entry.get("provenance", {})
            if data.get("license") == "CC-BY-3.0" and (
                    not meaningful(rule.get("credit_approval")) or
                    rule.get("credit_approval") != data.get("approval")):
                problems.append("Match the approved icon family and credit method")
        entry["icon_note"] = " · ".join(problems)


def strip(root, entry):
    icon = entry["icon"]
    parts = []
    for name, path in [("default", entry["source"]), *icon.get("states", {}).items()]:
        if not local_file(root, path) or not re.search(r"\.(png|svg|webp|gif|jpg)$", path, re.I):
            continue
        sizes = (16, 24, 32, 48, 64) if name == "default" else (32,)
        images = " ".join(f'<img loading="lazy" src="../../{quote(path)}" alt="{escape(name)} {n}px" '
                          f'style="width:{n}px;height:{n}px;object-fit:contain;display:inline-block;margin:2px">'
                          for n in sizes)
        parts.append(f'<div>{escape(name)} · {images}</div>')
    return "".join(parts)


def panel(root, entry):
    icon = entry["icon"]
    original = entry.get("provenance", {}).get("original")
    comparison = ""
    if isinstance(original, str) and original.lower().endswith(".svg") and local_file(root, original):
        comparison = (f'<div>Original SVG <img src="../../{quote(original)}" alt="Original icon" '
                      'loading="lazy" style="width:64px;height:64px;object-fit:contain;background:#777"></div>')
    lines = [f'<div><b>{label}</b> · {escape(icon[key])}</div>' for key, label in
             (("id", "Icon"), ("purpose", "Purpose"), ("rule", "Design rule"),
              ("parent", "Derived from"), ("used_in", "Used in"), ("observed", "Play check"))
             if icon.get(key)]
    return ('<a href="design-system.html#icons">Icon system</a> · 16 / 24 / 32 / 48 / 64 px'
            + comparison + strip(root, entry) + "".join(lines) + '<p class="flag">' + escape(entry["icon_note"]) + '</p>')


def gallery(root, rows):
    cards = []
    for entry, _, status in rows:
        if "icon_snapshot" in entry:
            cards.append(f'<article data-reviewed="{"yes" if status == "Verified" else "no"}">'
                         f'<div class="tag" data-state="{status}">{status}</div>'
                         f'<b>{escape(entry["name"])}</b> · {escape(entry["icon"].get("rule", ""))}'
                         + strip(root, entry) + escape(entry["icon_note"]) + '</article>')
    return ('<section id="icons"><h2>Shared icons</h2><a href="asset-library.html">Asset Library</a>'
            ' · 16 / 24 / 32 / 48 / 64 px' + "".join(cards) + '</section>') if cards else ""
