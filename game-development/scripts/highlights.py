"""Offline gameplay clip selection and owner review."""
import hashlib
from html import escape
import json
from pathlib import Path

from evidence import local_file, meaningful, read, version
import quality_review
import readiness

MARKER = "<!doctype html>\n<!-- game-development highlights v1 -->"
SCENE = ("id", "system", "scenario", "reproduce", "reason")
CUT = ("scene", "channel", "format", "duration", "storyboard", "claim", "build",
       "capture", "video", "rights", "review")


def records(root):
    data = json.loads(read(root / "highlights.json") or "{}",
                      object_pairs_hook=readiness.unique)
    if not isinstance(data, dict):
        raise ValueError("Expected an object")
    for key in ("candidates", "cuts"):
        rows = data.setdefault(key, [])
        if not isinstance(rows, list) or any(not isinstance(r, dict) for r in rows):
            raise ValueError(f"Check {key}")
    return data


def complete(row, fields):
    return all(meaningful(row.get(k)) for k in fields)


def signature(root, cut):
    name = cut.get("video")
    if not meaningful(name) or Path(name).suffix.lower() not in (".mp4", ".webm", ".mov"):
        return ""
    path = local_file(root, name)
    if not path:
        return ""
    digest = hashlib.sha256()
    with path.open("rb") as source:
        for block in iter(lambda: source.read(1048576), b""):
            digest.update(block)
    return readiness.fingerprint([digest.hexdigest(), *[cut.get(k) for k in
                                  ("claim", "channel", "scene", "build", "capture")]])


def status(cut, token, ids, current, stale):
    if not token or not complete(cut, CUT) or cut["scene"] not in ids:
        return "Missing", "Supply the selected scene, local video, release details and review."
    if cut["capture"] not in ("live", "scripted"):
        return "Missing", "Identify actual live or scripted gameplay."
    if not meaningful(cut.get("approval")) or cut.get("approved_token") != token:
        return "Needs verification", "Owner approval required for this cut and claim."
    if stale or not meaningful(current) or cut.get("unchanged") is False:
        return "Needs verification", "Refresh the review and match the current build."
    if cut["build"] != current and not (
            cut.get("compared_build") == current and cut.get("unchanged") is True
            and meaningful(cut.get("comparison")) and cut.get("compared_token") == token):
        return "Needs verification", "Compare against this build or replace and reapprove."
    return "Verified", cut["approval"]


def inspect(root, stale=False, scope=None, quality=None):
    try:
        data = records(root)
        if scope is None:
            scope = readiness.inspect(root).scope
        if quality is None:
            quality = quality_review.load(root)
        current = version(root)
        if current != quality["current"].get("build"):
            current = ""
        ids = [r.get("id") for r in data["candidates"]]
        reviewed = (bool(ids) and all(complete(r, SCENE) for r in data["candidates"])
                    and len(set(ids)) == len(ids) and meaningful(data.get("decision")))
        checks = [("highlights.selection", "Review shareable moments and explain the choice",
                   "Verified" if reviewed else "Missing",
                   data["decision"] if reviewed else "Record candidates and a decision in highlights.json.")]
        cuts = []
        for cut in data["cuts"]:
            token = signature(root, cut)
            cuts.append((cut, token, *status(cut, token, ids, current, stale)))
        primary = [r for r in cuts if r[0].get("primary") is True]
        task = "Approve a gameplay introduction for the primary channel"
        if scope.get("public") is False:
            result = ("N/A", "Private project per delivery.json. Optional cuts still require review before use.")
        elif scope.get("public") is not True:
            result = ("Missing", "Confirm release scope in delivery.json.")
        elif not reviewed or len(primary) != 1:
            result = ("Missing", "Finish selection and designate exactly one primary cut.")
        else:
            result = primary[0][2:]
        checks.append(("highlights.intro", task, *result))
        return checks, data["candidates"], cuts
    except (ValueError, OSError, RecursionError, RuntimeError) as exc:
        return [("highlights.records", "Check Highlights records", "Missing",
                 str(exc).replace("delivery.json key", "highlights.json key"))], [], []


def fields(row, keys):
    return "".join(f'<p><strong>{k.replace("_", " ").title()}</strong> · {escape(row[k])}</p>'
                   for k in keys if meaningful(row.get(k)))


def render(root, stale, style, badge, preview):
    checks, scenes, cuts = inspect(root, stale)
    parts = [MARKER, '<html lang="en"><meta charset="utf-8"><meta name="viewport" '
             'content="width=device-width,initial-scale=1"><title>Highlights</title>',
             f'<style>{style} video,img{{width:100%;max-height:65vh;object-fit:contain}}'
             'figure{margin:12px 0}section{margin-bottom:12px}</style><main><header>'
             '<a href="dashboard.html#checklist">← Dashboard</a><h1>Highlights</h1>'
             '<p>Local review only. Approval does not authorize posting.</p></header>']
    for _, task, state, note in checks:
        parts.append(f'<div class="row">{badge(state)} {escape(task)}<p>{escape(note)}</p></div>')
    parts.append('<h2>Scene candidates</h2><div class="grid">')
    if not scenes:
        parts.append("<section>Describe the system, setup, action, payoff and how to reproduce it.</section>")
    for row in scenes:
        parts.append("<section>" + fields(row, SCENE + ("source", "shot_review")) + "</section>")
    parts.append('</div><h2>Introduction cuts</h2><div class="grid">')
    if not cuts:
        parts.append("<section>Select a moment before recording. Add a local review cut to compare versions.</section>")
    for cut, token, state, note in sorted(cuts, key=lambda r: r[0].get("primary") is not True):
        name = "Primary" if cut.get("primary") is True else "Alternative"
        parts.append(f'<section><h2>{name} · {badge(state)}</h2><p>{escape(note)}</p>')
        if token:
            parts.append(preview(root, cut["video"]))
        if (meaningful(cut.get("thumbnail")) and local_file(root, cut["thumbnail"])
                and Path(cut["thumbnail"]).suffix.lower() in (".png", ".jpg", ".webp")):
            parts.append(preview(root, cut["thumbnail"]))
        parts.append(fields(cut, CUT + ("compared_build", "comparison", "publication", "metrics")))
        if token:
            parts.append(f'<details><summary>Review token</summary><code>{token}</code></details>')
        parts.append("</section>")
    return "".join(parts) + "</div></main></html>"
