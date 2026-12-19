"""Offline title screen evidence, shared by the dashboard and release checks."""
from html import escape
import json
from pathlib import Path

COMMON = {
    "research": "Compare launch routes and record the chosen scope.",
    "boot": "Test first launch, accessibility and safe entry.",
    "return": "Test resume, interruption and recovery on target devices.",
}
SPECIFIC = {
    "concept": "Record the owner's selection among four title concepts.",
    "layout": "Verify logo, actions, focus, readability and input.",
    "background": "Check framing, fallback art and performance.",
    "motion": "Check intro, idle, skip, reduced motion and transition.",
    "audio": "Check title music, ambience, interaction cues and mute.",
    "progression": "Test progress-dependent variants and spoiler protection.",
    "live": "Record owner approval of the working title screen in the build.",
}
MEDIA = {"concepts": "Design candidates", "capture": "In-game capture",
         "background": "Background", "motion": "Motion", "audio": "Music and effects"}
IMAGES = {".png", ".jpg", ".jpeg", ".webp", ".avif"}
VIDEO = {".webm", ".mp4", ".mov"}
AUDIO = {".wav", ".ogg", ".mp3", ".flac", ".m4a", ".opus"}


def load(root):
    path = root / "title-screen.json"
    if path.is_symlink():
        raise ValueError("Use a local title-screen.json")
    data = json.loads(path.read_text(encoding="utf8")) if path.exists() else {}
    if not isinstance(data, dict) or data.get("mode", "title") not in ("title", "direct"):
        raise ValueError("Expected title or direct mode")
    if data.get("selected", "") not in ("", "A", "B", "C", "D"):
        raise ValueError("Expected a title selection A–D")
    for group in MEDIA:
        files = data.get(group, {})
        if not isinstance(files, dict) or (group == "concepts" and set(files) - set("ABCD")):
            raise ValueError(f"Invalid title media group: {group}")
        for label, name in files.items():
            if not label.strip() or not isinstance(name, str) or not name or "\x00" in name:
                raise ValueError("Expected labeled title media paths")
            path = root.parent.parent.resolve() / name
            if Path(name).is_absolute() or ".." in Path(name).parts or path.resolve() != path:
                raise ValueError("Use project-relative title media without symlinks")
    return data


def available(root, files, formats):
    for name in files.values():
        path = root.parent.parent / name
        if path.suffix.lower() not in formats or not path.is_file() or not path.stat().st_size:
            return False
    return bool(files)


def rows(root, extra, evaluate):
    data = load(root)
    direct = data.get("mode") == "direct"
    empty = ("Missing", "")
    concepts = data.get("concepts", {})
    approved = False
    for key, task in {**COMMON, **SPECIFIC}.items():
        code = "title." + key
        status, note = evaluate(root, extra.get(code, empty))
        if direct and key in SPECIFIC:
            status, note = evaluate(root, extra.get("title", empty))
            if status != "N/A" or not decision(note) or not note.startswith("Owner approved direct - "):
                status, note = "Missing", "Record owner approval and reason for direct play."
        elif status == "N/A" and (key in COMMON or key in ("concept", "layout", "live")):
            status, note = "Missing", "Required for this launch route."
        elif status == "Verified":
            if key == "concept":
                selected = data.get("selected")
                approved = bool(selected and decision(note) and note.startswith(f"Owner approved {selected} - ")
                                and len({Path(v) for v in concepts.values()}) == 4
                                and available(root, concepts, IMAGES))
                if not approved:
                    status, note = "Needs verification", "Check A–D, selected concept and owner record."
            elif key == "live":
                if (not approved or not decision(note) or not note.startswith("Owner approved build - ")
                        or not available(root, data.get("capture", {}), IMAGES | VIDEO)):
                    status, note = "Needs verification", "Check selected concept, build capture and owner record."
            elif key in ("background", "audio", "motion"):
                formats = {"background": IMAGES | VIDEO, "audio": AUDIO, "motion": VIDEO | {".gif", ".apng", ".webp"}}
                if not available(root, data.get(key, {}), formats[key]):
                    status, note = "Needs verification", "Attach playable or viewable evidence."
        yield "Title screen", code, task, status, note


def decision(note):
    prefix, sep, evidence = note.partition(" - ")
    return bool(sep and prefix.startswith("Owner approved ") and
                any(c.isalnum() for c in evidence) and
                evidence.strip().upper() not in {"TODO", "TBD", "PENDING", "N/A", "NONE"})


def panel(root, extra, evaluate, badge, preview):
    data = load(root)
    mode = "Direct play" if data.get("mode") == "direct" else "Title and menu"
    parts = [f'<section id="title-screen"><h2>Title screen · {mode}</h2>']
    for _, key, task, status, note in rows(root, extra, evaluate):
        if data.get("mode") == "direct" and key.startswith("title.") and key[6:] in SPECIFIC:
            parts.append(f'<div class="row">{badge(status)} <code>title</code> {escape(note)}</div>')
            break
        parts.append(f'<div class="row">{badge(status)} <code>{key}</code> {task} {escape(note)}</div>')
    if data.get("mode") != "direct":
        parts.append('<h3>Selected concept · ' + escape(data.get("selected") or "Pending") + '</h3>')
        for key, title in MEDIA.items():
            files = data.get(key, {})
            labels = "ABCD" if key == "concepts" else files
            if not labels:
                continue
            parts.append(f'<h3>{title}</h3><div class="grid">')
            for label in labels:
                media = preview(root, files.get(label)) or '<p class="flag">No preview</p>'
                parts.append(f'<div><strong>{escape(label)}</strong>{media}</div>')
            parts.append("</div>")
    return "".join(parts) + '<a href="#top">Back to top</a></section>'
