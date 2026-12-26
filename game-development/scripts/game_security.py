"""Local game security evidence. Never invoke tools or embed project reports here."""
import hashlib
from html import escape
import json
import re
from pathlib import Path

from evidence import local_file, meaningful, read

MARKER = "<!doctype html>\n<!-- game-development security v1 -->"
BASE = {
    "files": "Local data, recovery and safe input handling",
    "secrets": "Credentials, logs and player privacy",
    "dependencies": "Engine, plugins and dependency advisories",
    "package": "Distribution contents, signing and update recovery",
}
FEATURES = {
    "local": "Profile separation and guest permissions",
    "online": "Service authorization, retries and recovery",
    "accounts": "Identity, session expiry and account switching",
    "cloud": "Cloud ownership and save conflicts",
    "multiplayer": "Authority, host loss and hidden information",
    "social": "Communication privileges, blocking and moderation",
    "ranking": "Record eligibility and trustworthy submissions",
    "competitive": "Independent verdicts, fairness and appeals",
    "economy": "Shared balances and duplicate grants",
    "purchases": "Transaction validation, restoration and refunds",
    "ugc": "External content isolation and safe rejection",
    "service": "Operational access, reporting and incident response",
}
TARGETS = {
    "steam": ("Steam identity and platform privileges", r"steam"),
    "web": ("Browser storage, origins and session boundaries", r"web|browser|html5"),
    "android": ("Android signing, permissions and integrity", r"android|google play"),
    "ios": ("Apple entitlements, privacy and transactions", r"\bios\b|ipad|iphone|app store"),
    "console": ("Console privileges, guests and cross-play", r"xbox|playstation|\bps[45]\b|switch|console"),
}
ENGINES = ("godot", "unity", "unreal", "other")
TOOLS = ("manual", "gitleaks", "osv-scanner", "syft", "grype", "trivy", "zizmor", "cargo-deny", "other")


def unique(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise ValueError("Duplicate key")
        result[k] = v
    return result


def record(root, name):
    path = root / (name + ".json")
    if not path.exists() and not path.is_symlink():
        return {}
    if path.is_symlink() or path.stat().st_size > 100000:
        raise ValueError("Invalid record")
    obj = json.loads(read(path), object_pairs_hook=unique)
    if not isinstance(obj, dict):
        raise ValueError("Expected object")
    return obj


def requirements(data, delivery, play):
    engine = data.get("engine")
    flags = data.get("features")
    if (engine not in ENGINES or not meaningful(data.get("basis")) or not isinstance(flags, list)
            or not all(isinstance(f, str) and f in FEATURES.keys() | TARGETS.keys() for f in flags)):
        raise ValueError("Define security scope")
    active = set(flags)
    targets = delivery.get("targets", [])
    if not isinstance(targets, list) or not all(meaningful(t) for t in targets):
        raise ValueError("Check delivery targets")
    for key, (_, pattern) in TARGETS.items():
        if any(re.search(pattern, target, re.I) for target in targets):
            active.add(key)
    if play.get("play") in ("online", "hybrid"):
        active.add("multiplayer")
        if "pvp" in play.get("modes", []):
            active.add("competitive")
        if play.get("voice", "off") != "off":
            active.add("social")
    if play.get("play") in ("local", "hybrid"):
        active.add("local")
    if play.get("steam"):
        active.add("steam")
    if delivery.get("online") or active & {"service", "cloud", "multiplayer", "ranking", "accounts", "competitive", "purchases", "social"}:
        active.add("online")
    if "online" in active and delivery.get("public"):
        active.add("service")
    if "purchases" in active:
        active.add("economy")
    level = (4 if active & {"competitive", "purchases", "economy"} else
             3 if active & {"multiplayer", "ranking", "ugc", "social"} else
             2 if "online" in active else 1)
    tasks = {**BASE, "engine": engine.title() + " runtime and export settings"}
    tasks.update({k: title for k, title in FEATURES.items() if k in active})
    tasks.update({k: title for k, (title, _) in TARGETS.items() if k in active})
    return level, tasks


def fingerprint(root, key, paths, context, cache):
    if not isinstance(paths, list) or not paths or not all(meaningful(p) for p in paths):
        return None
    files = {}
    for name in paths:
        if name not in cache:
            path = local_file(root, name)
            if not path:
                return None
            digest = hashlib.sha256()
            with path.open("rb") as stream:
                for block in iter(lambda: stream.read(65536), b""):
                    digest.update(block)
            cache[name] = digest.hexdigest()
        files[name] = cache[name]
    return hashlib.sha256(json.dumps([key, context, files], sort_keys=True).encode()).hexdigest()


def outcome(row, expected, stale):
    if isinstance(row, dict) and ("scan" in row or row.get("tool") in TOOLS[1:]):
        scan = row.get("scan")
        if scan != "completed":
            if scan == "pending":
                return "Needs verification", "Local scan pending."
            if scan == "missing":
                return "Missing", "Scanner unavailable. Check equivalent local coverage."
            return "Missing", "Complete the local scan and review coverage."
    if not isinstance(row, dict) or row.get("result") not in ("pass", "low", "blocked"):
        return "Missing", "Record a reviewed result."
    if row["result"] == "blocked":
        return "Missing", "Resolve material or untriaged risk and retest."
    tool = row.get("tool")
    if (tool not in TOOLS or not meaningful(row.get("observed")) or
            (tool != "manual" and not meaningful(row.get("version")))):
        return "Missing", "Record method, tool version and observation."
    if not expected:
        return "Missing", "Supply local inputs and evidence."
    low = row["result"] == "low"
    if low and not all(meaningful(row.get(k)) for k in ("reason", "plan")):
        return "Missing", "Explain residual risk and follow-up."
    if stale or expected != row.get("stamp"):
        return "Needs verification", "Review changed inputs or candidate."
    return "Verified", tool + (" · Low risk retained with plan" if low else " · Checked")


def inspect(root, stale=False):
    try:
        data = record(root, "security")
        delivery = record(root, "delivery")
        play = record(root, "multiplayer")
        current = record(root, "quality").get("current", {})
        level, tasks = requirements(data, delivery, play)
        checks = data.get("checks", {})
        if not isinstance(checks, dict) or not isinstance(current, dict):
            raise ValueError("Check records")
        digest = current.get("sha256")
        if digest is not None and (not isinstance(digest, str) or not re.fullmatch("[a-f0-9]{64}", digest)):
            raise ValueError("Invalid package digest")
        context = [data["engine"], sorted(tasks), delivery.get("targets"), play.get("play", "solo"),
                   play.get("modes"), play.get("entry"), play.get("voice"), play.get("spectators"),
                   [current.get("build"), digest] if digest else None]
        rows, stamps, cache = [], {}, {}
        for key, title in tasks.items():
            row = checks.get(key)
            if key == "package" and not digest and row is None:
                status, note = "Later", "Required for the release candidate."
            else:
                paths = row.get("inputs") if isinstance(row, dict) else None
                stamp = fingerprint(root, key, paths, context, cache)
                if stamp:
                    stamps[key] = stamp
                status, note = outcome(row, stamp, stale)
            rows.append(("Security", "security." + key, title, status, note))
        if checks.keys() - tasks.keys():
            rows.append(("Security", "security.scope", "Reconcile inactive checks", "Missing",
                         "Review scope changes before archiving old results."))
        return level, bool(digest), rows, stamps
    except (ValueError, OSError, TypeError, RecursionError):
        return 0, False, [("Security", "security.scope", "Review game security scope", "Missing",
                           "Check security.json, delivery, multiplayer and quality records.")], {}


def render(report, style, badge):
    level, candidate, rows, _ = report
    summary = f"Level {level}" if level else "Scope pending"
    phase = "Release candidate" if candidate else "Development"
    passed = sum(r[3] == "Verified" for r in rows)
    total = sum(r[3] != "Later" for r in rows)
    cards = []
    for _, key, title, status, note in rows:
        cards.append(f'<section id="{key}"><h3>{escape(title)}</h3>{badge(status)} '
                     f'<code>{key}</code><p>{escape(note)}</p></section>')
    return f"""{MARKER}
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Security</title><style>{style}
.controls{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,19rem),1fr));gap:1rem}}
.controls section{{margin:0;overflow-wrap:anywhere}}.controls h3{{margin-top:0}}
</style><body><main><nav><a href="dashboard.html#checklist">Checklist</a>
<a href="architecture.html">Architecture</a> <a href="multiplayer.html">Multiplayer</a></nav>
<h1>Security</h1><p>{summary} · {phase} · {passed} / {total} applicable checks verified</p>
<p>Local evidence only. Missing or changed checks block release. Inspect private findings outside this page.</p>
<div class="controls">{''.join(cards)}</div></main></body></html>"""


if __name__ == "__main__":
    _, _, rows, stamps = inspect(Path("docs/game"))
    for _, key, _, status, note in rows:
        print(key, status, note, stamps.get(key.split(".")[1], ""))
    raise SystemExit(int(any(row[3] not in ("Verified", "Later") for row in rows)))
