"""Read local Godot adoption records. Never load a scene or execute an add-on."""
from html import escape
from urllib.parse import urlsplit
import godot_demos
from evidence import local_file, meaningful, read


KINDS = {"asset": "Asset", "shader": "Shader", "template": "Template",
         "editor": "Editor plugin", "runtime": "Runtime plugin",
         "system": "Game system", "native": "Native extension"}
FIELDS = {"engine": "Godot version", "revision": "Pinned revision", "target": "Export target",
          "comparison": "Direct implementation vs reuse", "impact": "Impact",
          "inspection": "Source and permissions", "trial": "Isolated trial",
          "export_check": "Export test", "rollback": "Removal and recovery",
          "migration": "Save migration", "notice_review": "Notice review"}


def details(data):
    info = data.get("godot", {})
    if not isinstance(info, dict):
        raise ValueError("Expected a Godot object")
    return info


def applies(data):
    if "godot" in data or godot_demos.official(data):
        return True
    try:
        url = urlsplit(data.get("url") or "")
        return (url.hostname == "store.godotengine.org" or
                (url.hostname == "godotengine.org" and url.path.startswith("/asset-library/asset")))
    except (AttributeError, TypeError, ValueError):
        return False


def label(data):
    if not applies(data):
        return ""
    kind = details(data).get("kind")
    return KINDS.get(kind, "Unclassified") if isinstance(kind, str) else "Unclassified"


def notice_route(data):
    info = details(data)
    plugin = info.get("kind") in ("editor", "runtime", "system")
    native = info.get("kind") == "native" and meaningful(info.get("binary_review"))
    return ((plugin or native)
            and info.get("impact") == "local" and info.get("code_only") is True
            and info.get("notice_only") is True and meaningful(info.get("notice_review"))
            and data.get("license") in ("MIT", "ISC", "BSD-2-Clause", "BSD-3-Clause")
            and data.get("redistribution") is True and data.get("public_repository") is True)


def notice_text(root, data):
    name = details(data).get("license_file")
    path = local_file(root, name) if isinstance(name, str) else None
    return read(path).strip() if path else ""


def checks(root, data, files):
    info = details(data)
    missing = godot_demos.checks(data)
    if label(data) == "Unclassified":
        missing.append("Godot type")
    if info.get("kind") == "native" and not meaningful(info.get("binary_review")):
        missing.append("native binary origin and target verification")
    impact = info.get("impact")
    if impact not in ("local", "architecture", "save", "both"):
        missing.append("Godot impact classification")
    elif impact != "local" and not meaningful(data.get("approval")):
        missing.append("owner decision on architecture or saves")
    for key, title in FIELDS.items():
        if key in ("notice_review", "impact") or (key == "migration" and impact not in ("save", "both")):
            continue
        if not meaningful(info.get(key)):
            missing.append(title)
    if info.get("passed") is not True or "godot.proof" not in files:
        missing.append("passing Godot trial and export evidence")
    if notice_route(data):
        if "godot.license_file" not in files or not meaningful(notice_text(root, data)):
            missing.append("full license text")
        if info["kind"] != "editor":
            credits = data.get("credits")
            path = local_file(root, credits) if isinstance(credits, str) else None
            if (not path or path.name == "THIRD_PARTY_NOTICES.draft.md"
                    or not meaningful(data.get("credit_check"))
                    or " ".join(notice_text(root, data).split()) not in " ".join(read(path).split())):
                missing.append("full license in packaged notices")
    return missing


def panel(root, data, preview, candidate):
    if not applies(data):
        return ""
    info = details(data)
    result = [f"<h3>Godot · {label(data)}</h3>", godot_demos.panel(data)]
    if meaningful(info.get("binary_review")):
        result.append(f'<div><b>Binary review</b> · {escape(info["binary_review"])}</div>')
    for key, title in FIELDS.items():
        if meaningful(info.get(key)):
            result.append(f"<div><b>{title}</b> · {escape(info[key])}</div>")
    if not candidate:
        proof = info.get("proof")
        if isinstance(proof, str) and local_file(root, proof):
            result.append(f"<div>Godot evidence · {escape(proof)}</div>" + preview(root, proof))
        if notice_route(data):
            result.append("<div>Check the full license in the local notices draft.</div>")
    return "".join(result)
