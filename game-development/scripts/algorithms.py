"""Review local engine exports. No remote requests or simulated evidence."""
import hashlib
from html import escape
import json
import re

from evidence import local_file, meaningful, read, version
import algorithm_views as views
import material_review
from map_page import asset_id

MARKER = "<!doctype html>\n<!-- game-development algorithms v1 -->"
FIELDS = ("rule", "comparison", "decision", "budget", "observation")


def inspect_item(root, item, stale):
    if not meaningful(item.get("export")):
        raise ValueError("Attach an engine export")
    path = local_file(root, item["export"])
    if not path or path.suffix.lower() != ".json" or path.stat().st_size > 2000000:
        raise ValueError("Use a local JSON capture up to 2 MB")
    raw = path.read_bytes()
    data = json.loads(raw)
    if not isinstance(data, dict) or data.get("origin") != "game" or data.get("id") != item["id"]:
        raise ValueError("Use matching game output, not a tutorial or simulation")
    cases = data.get("cases")
    if not isinstance(cases, list) or not 1 <= len(cases) <= 32:
        raise ValueError("Export 1–32 representative captures")
    for case in cases:
        if not isinstance(case, dict) or not all(meaningful(case.get(k)) for k in ("input", "result", "performance")):
            raise ValueError("Record each input, observed result and performance")
    chart = views.compare(cases)
    current = version(root)
    payload = json.dumps({k: v for k, v in item.items() if k != "reviewed"}, sort_keys=True).encode()
    stamp = hashlib.sha256(payload + b"\\0" + raw).hexdigest()
    info = f'<p>Build · {escape(str(data.get("build", "")))}</p>' + "".join(
        f'<p><strong>{k.title()}</strong> · {escape(str(item.get(k, "")))}</p>' for k in FIELDS)
    info += chart + f'<details><summary>Review fingerprint</summary><code>{stamp}</code></details>'
    missing = [k for k in FIELDS if not meaningful(item.get(k))]
    if missing:
        return "Missing", "Record " + ", ".join(missing), info
    if not meaningful(current) or data.get("build") != current or stale:
        return "Needs verification", "Recheck the current build", info
    if len({c["input"].strip() for c in cases}) < 2 or not any(c.get("boundary") is True for c in cases):
        return "Missing", "Compare distinct inputs including a boundary case", info
    if any(c.get("passed") is not True for c in cases):
        return "Missing", "Resolve failed or unchecked captures", info
    if item.get("reviewed") != stamp:
        return "Needs verification", "Review gameplay, edge cases and performance", info
    return "Verified", item["observation"], info


def inspect(root, stale=False):
    try:
        data = json.loads(read(root / "algorithms.json") or "{}")
        if not isinstance(data, dict) or not isinstance(data.get("systems", []), list):
            raise ValueError("Expected systems list")
        systems = data.get("systems", [])
        if not systems:
            if meaningful(data.get("excluded")):
                yield "alg.scope", "Algorithm scope", "N/A", data["excluded"], ""
                return
            raise ValueError("Register algorithms critical to game rules, fairness or performance, or explain why none qualify in algorithms.json")
        if data.get("excluded"):
            raise ValueError("Remove exclusion when systems are present")
        ids = set()
        for item in systems:
            key = item.get("id") if isinstance(item, dict) else None
            if not isinstance(key, str) or not re.fullmatch("[a-z][a-z0-9-]*", key) or key in ids or key == "scope":
                raise ValueError("Specify unique lowercase system IDs")
            ids.add(key)
            try:
                result = inspect_item(root, item, stale)
            except (OSError, ValueError, OverflowError, RecursionError) as exc:
                result = ("Missing", str(exc), "")
            yield "alg." + key, key.replace("-", " ").title(), *result
    except (ValueError, OSError, RecursionError) as exc:
        yield "alg.scope", "Algorithm scope", "Missing", str(exc), ""


def render(root, stale, style, badge, assets=(), maps=()):
    cards = []
    for key, label, status, note, info in inspect(root, stale):
        for region in maps:
            if key != "alg.scope" and key[4:] in region.get("item", {}).get("algorithms", []):
                info += f'<p><a href="maps.html#map-{region["key"]}">Map · {region["key"]}</a> {badge(region["status"])}</p>'
                if "ldtk" in region:
                    source = region["ldtk"]
                    grids = ", ".join(name for name, _, _ in source["grids"])
                    info += (f'<p>LDtk · {escape(source["name"])} · IntGrid · {escape(grids or "—")} · '
                             f'{len(source["refs"])} entity links</p>'
                             f'<p>Route check · {escape(str(region["scene"].get("routes", "Pending")))}</p>')
        for entry, _, state in assets:
            if key != "alg.scope" and entry.get("surface", {}).get("algorithm") == key[4:]:
                info += material_review.link(entry, state, asset_id, badge)
            if "shader_id" in entry and key != "alg.scope" and entry["shader"].get("algorithm") == key[4:]:
                info += (f'<p><a href="shader-lab.html#{entry["shader_id"]}">Shader Lab · '
                         f'{escape(entry["name"])}</a> {badge(state)}</p>')
        cards.append(f'<article id="{escape(key)}"><h2>{escape(label)}</h2>'
                     f'{badge(status)} · {escape(note)}{info}</article>')
    return f"""{MARKER}
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Algorithms</title><style>{style}{views.STYLE}</style><body><main>
<nav><a href="dashboard.html#checklist">Development checklist</a> · <a href="architecture.html">Architecture</a></nav>
<h1>Algorithms</h1><p>Only systems critical to game rules, fairness or performance belong here.</p>
<p>Compare recorded game inputs and results. Changing a selection does not run the engine.</p>
{"".join(cards)}</main><script>{views.JS}</script></body></html>"""
