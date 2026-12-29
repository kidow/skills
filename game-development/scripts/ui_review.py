"""Local UI evidence shared by references, inspector and checklist."""
import base64
import hashlib
from html import escape
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

from evidence import local_file, meaningful, read

FIELDS = ("task", "target", "build", "layout", "visibility", "interaction", "coverage")
REF = ("game", "platform", "state", "observed", "decision", "date")
TITLES = {"ui-references": "UI References", "ui-inspector": "UI Inspector"}


def link(value):
    if not isinstance(value, str) or re.search(r"[\s\\\x00-\x1f]", value):
        return False
    url = urlsplit(value)
    return url.scheme == "https" and url.hostname and url.username is None


def picture(root, name):
    file = local_file(root, name) if meaningful(name) else None
    if not file or file.stat().st_size > 12_000_000:
        raise ValueError("Provide a local screenshot up to 12 MB")
    data = file.read_bytes()
    if data.startswith(b"\x89PNG\r\n\x1a\n") and len(data) > 32 and data[12:16] == b"IHDR":
        kind = "png"
    elif data.startswith(b"\xff\xd8\xff") and data.endswith(b"\xff\xd9"):
        kind = "jpeg"
    else:
        raise ValueError("Use PNG or JPEG screenshots")
    return kind, data


def uri(image):
    kind, raw = image
    return f"data:image/{kind};base64," + base64.b64encode(raw).decode()


def collect(root, stale=False):
    try:
        data = json.loads(read(root / "ui-review.json") or "{}")
        if not isinstance(data, dict) or not isinstance(data.get("screens", []), list):
            raise ValueError("Expected a screens array")
        if not data.get("screens"):
            if meaningful(data.get("excluded")):
                yield "scope", "UI scope", "N/A", data["excluded"], {}, {}
                return
            raise ValueError("Identify representative screens in ui-review.json or explain why there is no UI")
        if data.get("excluded"):
            raise ValueError("Remove the exclusion when screens exist")
        seen = {"scope"}
        for item in data["screens"]:
            key = item.get("id") if isinstance(item, dict) else None
            if not isinstance(key, str) or not re.fullmatch("[a-z][a-z0-9-]*", key) or key in seen:
                raise ValueError("Each screen needs a unique lowercase ID")
            seen.add(key)
            images = {}
            try:
                refs = item.get("references", [])
                if not isinstance(refs, list):
                    raise ValueError("Expected a reference list")
                missing = [k for k in FIELDS if not meaningful(item.get(k))]
                if not refs:
                    missing.append("reference research")
                for i, ref in enumerate(refs):
                    if not isinstance(ref, dict) or not link(ref.get("url")):
                        raise ValueError("Use public HTTPS reference links")
                    missing.extend(f"reference {i+1} {k}" for k in REF if not meaningful(ref.get(k)))
                    if ref.get("preview"):
                        if not meaningful(ref.get("permission")):
                            raise ValueError("Record preview permission before including an external image")
                        images[i] = picture(root, ref["preview"])
                if not any(meaningful(r.get("timestamp")) for r in refs) and not meaningful(item.get("video_gap")):
                    missing.append("video timestamp or documented gap")
                for field in ("capture", "before"):
                    if item.get(field):
                        images[field] = picture(root, item[field])
                if "capture" not in images:
                    missing.append("game screenshot")
                payload = {k: v for k, v in item.items() if k != "reviewed"}
                digest = hashlib.sha256(json.dumps(payload, sort_keys=True).encode())
                for _, raw in images.values():
                    digest.update(hashlib.sha256(raw).digest())
                stamp = digest.hexdigest()
                if missing:
                    status, note = "Missing", "Check " + ", ".join(missing)
                elif item.get("passed") is not True:
                    status, note = "Missing", "Resolve open findings and verify in play"
                elif stale or item.get("reviewed") != stamp:
                    status, note = "Needs verification", "Recheck the screen and evidence"
                else:
                    status, note = "Verified", item["coverage"]
                yield key, str(item.get("task") or key), status, note, dict(item, stamp=stamp), images
            except (ValueError, OSError) as exc:
                yield key, key, "Missing", str(exc), {}, {}
    except (ValueError, OSError, RecursionError) as exc:
        yield "scope", "UI scope", "Missing", str(exc), {}, {}


def page(root, rows, name, style, badge, fx_html=""):
    title = TITLES[name]
    marker = f"<!doctype html>\n<!-- game-development {name} v1 -->"
    inspector = name == "ui-inspector"
    other = "ui-references" if inspector else "ui-inspector"
    cards = []
    for key, label, status, note, item, images in rows:
        body = [f'<article id="{key}"><h2>{escape(label)}</h2>{badge(status)} · {escape(note)}',
                f'<p><a href="{other}.html#{key}">{TITLES[other]} ↗</a></p>']
        if item:
            for field in (FIELDS[1:] if inspector else ("target", "build", "video_gap")):
                if item.get(field):
                    body.append(f'<p><strong>{field.title()}</strong> · {escape(str(item[field]))}</p>')
            if not inspector:
                for i, ref in enumerate(item["references"] if "references" in item else []):
                    body.append(f'<div class="source"><a href="{escape(ref["url"])}" target="_blank" rel="noreferrer">{escape(str(ref.get("game","Source")))}</a>')
                    for field in ("platform", "state", "date", "timestamp", "observed", "decision", "permission"):
                        if ref.get(field):
                            body.append(f'<p>{field.title()} · {escape(str(ref[field]))}</p>')
                    if i in images:
                        body.append(f'<img loading="lazy" alt="Licensed reference" src="{uri(images[i])}">')
                    body.append("</div>")
            elif "capture" in images:
                body.append('<div class="viewer">')
                for field in ("capture", "before"):
                    if field in images:
                        body.append(f'<img loading="lazy" alt="{field}" src="{uri(images[field])}">')
                body.append("</div>")
            if inspector:
                body.append(f'<details><summary>Review fingerprint</summary><code>{item["stamp"]}</code></details>')
        cards.append("".join(body) + "</article>")
    js = Path(__file__).with_name("ui_inspector.js").read_text(encoding="utf8") if inspector else ""
    return marker, f"""{marker}
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><style>{style}
article{{margin:2rem 0;overflow-wrap:anywhere}}.source{{background:#f0f5f6;color:#18313b;padding:1rem;margin:.7rem 0}}
article img,canvas{{display:block;max-width:100%;height:auto}}canvas{{touch-action:none;cursor:crosshair}}
.tools{{display:flex;flex-wrap:wrap;align-items:center;gap:.7rem;margin:1rem 0}}
.tools input[type=number]{{width:5em}}.tools select,.tools button{{padding:.4em}}
.viewer output{{display:block;padding:.7rem 0;font-variant-numeric:tabular-nums}}
</style><body><main><nav><a href="dashboard.html#checklist">Checklist</a> · <a href="{other}.html">{TITLES[other]}</a> ·
<a href="design-system.html">Design System</a> · <a href="design-system.html#showcase">Components</a> · <a href="asset-library.html">Asset Library</a></nav>
<h1>{title}</h1><label>Find a screen <input type="search" id="search"></label>
{fx_html}{"".join(cards)}</main><script>
document.querySelector('#search').oninput = e => document.querySelectorAll('article').forEach(a =>
 a.hidden = !a.textContent.toLowerCase().includes(e.target.value.toLowerCase()));
{js}</script></body></html>"""
