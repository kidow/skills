"""Local provenance and comparison records. Never fetch remote assets."""
import hashlib
import json
import re
from urllib.parse import urlsplit
from html import escape

from evidence import meaningful, local_file, read
import godot_assets
import godot_demos


def valid_url(value):
    if not isinstance(value, str) or re.search(r"[\s\\\x00-\x1f]", value):
        return False
    try:
        url = urlsplit(value)
        return (url.scheme == "https" and bool(url.hostname) and url.username is None
                and not url.query and not url.fragment and url.port in (None, 443))
    except ValueError:
        return False


MODEL_FIELDS = {
    "uid": "Model UID", "format": "Downloaded format", "acquisition": "Official channel",
    "comparison": "Style and quality vs direct build", "effort": "Adaptation vs build cost",
    "rights_review": "Model and component rights", "engine_review": "Runtime observations",
}


MARKET_FIELDS = {
    "tier": "Edition", "format": "File formats", "contents": "Included assets and animations",
    "gaps": "Edition limits", "effort": "Adaptation vs direct creation",
    "role": "Design role", "identity_approval": "Representative design exception",
    "purchase_approval": "Spending approval", "rights_review": "Rights and intended use",
    "export_review": "Distribution test",
}


def market_url(url):
    return valid_url(url) and urlsplit(url).hostname in ("gamedevmarket.net", "www.gamedevmarket.net")


def market_checks(data):
    url = data.get("url")
    if not market_url(url) or not re.fullmatch(r"/asset/[^/]+/?", urlsplit(url).path):
        yield "GameDev Market product page"
    if data.get("license") != "GameDev Market Pro Licence":
        yield "verify the standard GameDev Market Pro Licence"
    if data.get("redistribution") is not False or data.get("public_repository") is not False:
        yield "keep originals and derivatives private"
    if data.get("tier") not in ("free", "paid"):
        yield "free or paid edition"
    elif data["tier"] == "paid" and not meaningful(data.get("purchase_approval")):
        yield "spending approval"
    if data.get("role") not in ("supporting", "signature"):
        yield "supporting or signature role (no logo or trademark)"
    elif data["role"] == "signature" and not meaningful(data.get("identity_approval")):
        yield "representative design exception"
    for key in ("format", "contents", "gaps", "effort", "rights_review", "export_review"):
        if not meaningful(data.get(key)):
            yield MARKET_FIELDS[key]
    if data.get("rights_cleared") is not True or data.get("export_passed") is not True:
        yield "confirm permitted use and packaged build checks"


def provider(data):
    url = data.get("url")
    if ((valid_url(url) and urlsplit(url).hostname in ("game-icons.net", "www.game-icons.net"))
            or str(data.get("provider", "")).strip().casefold() == "game-icons.net"):
        return "Game-icons.net"
    if market_url(url) or str(data.get("provider", "")).strip().casefold() in ("gamedev market", "gamedevmarket"):
        return "GameDev Market"
    if ((valid_url(url) and urlsplit(url).hostname in ("sketchfab.com", "www.sketchfab.com"))
            or str(data.get("provider", "")).strip().casefold() == "sketchfab"):
        return "Sketchfab"
    if meaningful(data.get("provider")):
        return data["provider"].strip()
    if valid_url(data.get("url")) and urlsplit(data["url"]).hostname in ("opengameart.org", "www.opengameart.org"):
        return "OpenGameArt"
    return "Unknown"


def field(entry):
    if "provenance" in entry and "oga" in entry:
        raise ValueError("Use one provenance record per asset")
    return "provenance" if "provenance" in entry else "oga" if "oga" in entry else None


def shortlist(root):
    raw = read(root / "asset-candidates.json")
    rows = json.loads(raw) if raw else []
    if not isinstance(rows, list):
        raise ValueError("Expected a list of asset candidates")
    for row in rows:
        if (not isinstance(row, dict) or not valid_url(row.get("url"))
                or not all(meaningful(row.get(k)) for k in ("name", "reason"))):
            raise ValueError("Each candidate needs a name, HTTPS source page and comparison reason")
    return rows


def snapshot(root, data):
    result = {"record": data, "files": {}}
    files = ("original", "notice", "credits")
    if provider(data) == "GameDev Market":
        files += ("export_evidence",)
    if provider(data) == "Sketchfab":
        files += ("engine_evidence",)
    paths = {key: data.get(key) for key in files}
    if "godot" in data:
        paths.update({"godot." + key: godot_assets.details(data).get(key)
                      for key in ("proof", "license_file")})
    for key, name in paths.items():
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


def model_checks(data):
    uid = data.get("uid")
    url = data.get("url")
    if (not isinstance(uid, str) or not re.fullmatch("[0-9a-f]{32}", uid)
            or not valid_url(url) or urlsplit(url).hostname not in ("sketchfab.com", "www.sketchfab.com")
            or not re.fullmatch(r"/3d-models/(?:[^/]+-)?" + uid + "/?", urlsplit(url).path)):
        yield "Sketchfab model page matching UID"
    if data.get("acquisition") not in ("website", "api"):
        yield "official Sketchfab download"
    if data.get("rights_cleared") is not True:
        yield "third-party rights clearance"
    if data.get("engine_passed") is not True:
        yield "engine acceptance"
    for key in ("format", "comparison", "effort", "rights_review", "engine_review"):
        if not meaningful(data.get(key)):
            yield MODEL_FIELDS[key]
    if data.get("acquisition") == "api" and str(data.get("format")).lower() not in ("glb", "gltf", "usdz"):
        yield "API delivery format"
    if data.get("license") != "CC0-1.0" and not re.fullmatch(
            r"CC-BY(?:-SA|-ND)?-[1-4]\.0|CC-BY(?:-SA|-ND)?-2\.5", str(data.get("license"))):
        yield "confirmed commercial CC license ID"


def assess(root, entry, review, status):
    key = field(entry)
    data = entry[key]
    if not isinstance(data, dict):
        raise ValueError("Expected a provenance object")
    current = snapshot(root, data)
    missing = [k for k in ("author", "license", "checked", "credit", "changes", "style", "used_in")
               if not meaningful(data.get(k))]
    if not valid_url(data.get("url")):
        missing.append("submission URL")
    if data.get("commercial") is not True:
        missing.append("commercial use clearance")
    required = ["original", "notice"]
    if provider(data) == "Game-icons.net":
        url = data.get("url")
        if not valid_url(url) or urlsplit(url).hostname not in ("game-icons.net", "www.game-icons.net") or not urlsplit(url).path.endswith(".html"):
            missing.append("Game-icons.net icon page")
        if data.get("license") not in ("CC-BY-3.0", "CC0-1.0", "Public Domain"):
            missing.append("individual icon licence")
        if data.get("license") == "CC-BY-3.0":
            credit = str(data.get("credit"))
            if not all(str(value) in credit for value in (data.get("author"), url, "https://creativecommons.org/licenses/by/3.0/")):
                missing.append("creator, icon page and CC BY 3.0 link in credit")
    if provider(data) == "GameDev Market":
        missing.extend(market_checks(data))
        required.append("export_evidence")
    if godot_assets.applies(data):
        missing.extend(godot_assets.checks(root, data, current["files"]))
    if provider(data) == "Sketchfab":
        missing.extend(model_checks(data))
        required.append("engine_evidence")
    if key == "provenance":
        if provider(data) == "Unknown":
            missing.append("provider")
        for flag in ("modification", "modified", "redistribution", "public_repository", "attribution"):
            if type(data.get(flag)) is not bool:
                missing.append(flag)
        if data.get("modified") and not data.get("modification"):
            missing.append("permission to modify")
        if data.get("public_repository") and not data.get("redistribution"):
            missing.append("conflicting redistribution rights")
        if data.get("public_repository") is False:
            for item in ("alternative", "approval", "restore", "private_check"):
                if not meaningful(data.get(item)):
                    missing.append(item)
        if data.get("license") == "CC0-1.0" and data.get("attribution"):
            missing.append("reconcile CC0 and attribution terms")
    elif provider(data) != "OpenGameArt":
        missing.append("use provenance for other providers")
    license_id = str(data.get("license", "")).upper()
    if license_id.startswith("CC-BY-NC"):
        missing.append("noncommercial license conflicts with commercial clearance")
    if license_id.startswith("CC-BY-ND") and data.get("modified"):
        missing.append("no-derivatives license conflicts with modified distribution")
    if key == "provenance" and license_id.startswith("CC-BY") and data.get("attribution") is not True:
        missing.append("Creative Commons attribution required")
    if data.get("attribution") is True or (key == "oga" and data.get("license") != "CC0-1.0"):
        required.append("credits")
        if key == "provenance" and not meaningful(data.get("credit_check")):
            missing.append("in-game credit comparison")
        if isinstance(data.get("credits"), str) and data["credits"].endswith(DRAFT):
            missing.append("shipped credits instead of draft")
        elif key == "provenance" and "credits" in current["files"] and meaningful(data.get("credit")):
            text = local_file(root, data["credits"]).read_text(encoding="utf8", errors="replace")
            if " ".join(data["credit"].split()) not in " ".join(text.split()):
                missing.append("credit line in shipped text")
    if data.get("license") != "CC0-1.0":
        if not meaningful(data.get("approval")) and not (key == "provenance" and godot_assets.notice_route(data)):
            missing.append("owner approval reference")
        if not meaningful(data.get("obligations")):
            missing.append("license obligations")
    missing.extend(key for key in required if key not in current["files"])
    if missing:
        return "Missing", "Check " + ", ".join(missing)
    saved = review.get("snapshot", {})
    if status == "Verified" and (saved.get(key) != current or
                                 saved.get("sha256") != snapshot(root, {"original": entry["source"]})["files"].get("original")):
        return "Needs verification", "Source or provenance changed. Repeat review."
    return status, "Check rights, style and in-game use." if status != "Verified" else "Reviewed"


def panel(root, data, preview, candidate=False):
    url = data.get("url")
    parts = ['<div class="oga">']
    market = provider(data) == "GameDev Market"
    if market:
        parts.append("<h3>GameDev Market</h3>")
        for key, title in MARKET_FIELDS.items():
            if meaningful(data.get(key)):
                parts.append(f'<div><b>{title}</b> · {escape(data[key])}</div>')
        if candidate:
            parts.append("<p>Public listing only · Owner approval before download</p>")
        else:
            for key, title in (("rights_cleared", "Rights"), ("export_passed", "Packaged build")):
                label = "Confirmed" if data.get(key) is True else "Review required"
                parts.append(f'<div>{title} · {label}</div>')
            proof = data.get("export_evidence")
            if isinstance(proof, str) and local_file(root, proof):
                parts.append(f'<div>Export evidence · {escape(proof)}</div>')
    parts.append(godot_assets.panel(root, data, preview, candidate))
    if provider(data) == "Sketchfab":
        parts.append("<h3>Sketchfab model</h3>")
        for key, title in MODEL_FIELDS.items():
            if meaningful(data.get(key)):
                parts.append(f'<div><b>{title}</b> · {escape(data[key])}</div>')
        if not candidate:
            for key, title in (("rights_cleared", "Rights"), ("engine_passed", "Engine test")):
                label = "Confirmed" if data.get(key) is True else "Review required"
                parts.append(f'<div>{title} · {label}</div>')
            proof = data.get("engine_evidence")
            if isinstance(proof, str) and local_file(root, proof):
                parts.append(f'<div>Engine evidence · {escape(proof)}</div>' + preview(root, proof))
    if valid_url(url):
        parts.append(f'<a href="{escape(url)}" target="_blank" rel="noopener noreferrer">{escape(provider(data))} source ↗</a>')
    if not candidate or market:
        label = {True: "Cleared", False: "Blocked"}.get(data.get("commercial")) if type(data.get("commercial")) is bool else "Unconfirmed"
        parts.append(f'<p>Commercial use · {label}</p>')
    for key in ("modification", "modified", "redistribution", "public_repository", "attribution"):
        value = data.get(key)
        label = ("Yes" if value else "No") if type(value) is bool else "Unconfirmed"
        parts.append(f'<div>{key.replace("_", " ").title()} · {label}</div>')
    for key in ("author", "license", "checked", "credit", "obligations", "approval", "changes", "style", "used_in",
                "alternative", "private_check", "restore", "credit_check"):
        if isinstance(data.get(key), str):
            parts.append(f'<div><b>{key.replace("_", " ").title()}</b> · {escape(data[key])}</div>')
    for key in (() if market else ("original", "notice", "credits")):
        name = data.get(key)
        if isinstance(name, str) and local_file(root, name):
            parts.append(f'<div>{key.title()} · {escape(name)}</div>')
            if key == "original":
                parts.append(preview(root, name))
    return "".join(parts) + "</div>"


def candidates(root, preview, rows):
    cards = []
    for row in rows:
        cards.append(f'<section data-status="Candidate" data-origin="Shortlist" data-provider="{escape(provider(row))}" data-godot="{godot_assets.label(row)}" data-demo="{escape(godot_demos.topic(row))}" data-trial="{godot_demos.mode(row)}" data-play="{godot_demos.play_mode(row)}"><small>Comparison only</small>'
                     f'<h2>{escape(row["name"])}</h2><p>{escape(row["reason"])}</p>'
                     + panel(root, row, preview, True) + "</section>")
    if not cards:
        return ""
    return ('<div id="shortlist"><h2>Asset shortlist</h2><p>Excluded from required checks</p>'
            '<div class="grid">' + "".join(cards) + '</div></div>')


DRAFT = "THIRD_PARTY_NOTICES.draft.md"


def notices(root, rows, publish):
    """Replace only an intact generated draft. Keep private decisions out of the copy."""
    path = root / DRAFT
    blocks = []
    for entry, _, status in rows:
        key = field(entry)
        if not key:
            continue
        data = entry[key]
        fields = [entry["name"], provider(data), data.get("author"), data.get("license"),
                  data.get("url") if valid_url(data.get("url")) else None, data.get("credit"),
                  data.get("changes"), status]
        lines = [" ".join(v.split()) if meaningful(v) else "[check]" for v in fields]
        block = "\n".join("    " + line for line in lines)
        if godot_assets.notice_route(data):
            license_text = godot_assets.notice_text(root, data) or "[missing license text]"
            block += "\n\n" + "\n".join("    " + line for line in license_text.splitlines())
        blocks.append(block)
    if not blocks and not path.exists():
        return ""
    def marker(body):
        return "<!-- Asset notices " + hashlib.sha256(body.encode()).hexdigest() + " -->"
    if path.is_symlink() or (path.exists() and not path.is_file()):
        return "Preserved unrelated draft path. Review credits manually."
    if path.exists():
        old, _, body = read(path).partition("\n")
        if old != marker(body):
            return "Preserved edited draft. Reconcile credits manually."
    body = ("# Third-party notices · internal draft\n\n"
            "Review terms and required wording against the packaged credits before distribution.\n\n"
            + ("\n\n".join(blocks) or "No adopted imports.") + "\n")
    publish(path, marker(body) + "\n" + body, "<!-- Asset notices ")
    return f'<a href="{DRAFT}">Review local credit draft</a>'
