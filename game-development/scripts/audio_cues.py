"""Use the same production record for the library, review snapshot and checklist."""
from html import escape

from evidence import meaningful


def record(entry):
    return entry.get("voice", entry.get("sfx"))


def validate(entry):
    if "sfx" in entry and "voice" in entry:
        raise ValueError("Use separate records for effects and spoken lines")
    if "sfx" not in entry and "voice" not in entry:
        return
    cue = record(entry)
    if not isinstance(cue, dict):
        raise ValueError("Expected a voice or SFX record")
    if "sfx" in entry:
        if entry["category"] != "Audio" or cue.get("kind", "effect") not in ("effect", "reaction"):
            raise ValueError("Use Audio with SFX kind effect or reaction")
        if not isinstance(cue.get("trigger"), str) or not cue["trigger"].strip():
            raise ValueError("Invalid SFX trigger")
    for key in ("tool", "reason", "speaker", "emotion", "design"):
        if key in cue and not isinstance(cue[key], str):
            raise ValueError(f"Expected audio text: {key}")
    if type(cue.get("temporary", False)) is not bool:
        raise ValueError("Expected boolean temporary flag")


def snapshot(entry):
    cue = record(entry)
    comparisons = ("takes",) if "voice" in entry else ("variants", "layers")
    return {k: v for k, v in cue.items() if k not in comparisons}


def labels(entry):
    cue = record(entry)
    if cue is None:
        return {}
    speech = "voice" in entry
    kind = "Dialogue" if speech else (
        "Wordless reaction" if cue.get("kind") == "reaction" else "Sound effect")
    tool = cue.get("tool", "").strip()
    return dict(kind=kind, tool=tool if meaningful(tool) else "Unrecorded",
                default="Mirli" if speech else "Earshot",
                speaker=cue.get("speaker", "").strip(), locale=cue.get("locale", "") if speech else "")


def assess(entry, row, status):
    cue = record(entry)
    speech = "voice" in entry
    info = labels(entry)
    tool, expected = info["tool"], info["default"]
    issues = []
    if cue.get("temporary"):
        issues.append("Replace the temporary cue")
    if tool == "Unrecorded":
        issues.append(f"Record the actual source. Default for new work: {expected}")
    elif speech and tool.casefold() == "earshot":
        issues.append("Use the actual speech source. Earshot cannot synthesize dialogue")
    elif tool.casefold() != expected.casefold() and not meaningful(cue.get("reason")):
        issues.append("Explain the alternative to " + expected)
    if not speech and cue.get("kind") == "reaction":
        if not all(meaningful(cue.get(key)) for key in ("speaker", "emotion")):
            issues.append("Identify the character or group and reaction direction")
    if status == "Verified":
        field = "voice" if speech else "sfx"
        if row.get("snapshot", {}).get(field) != snapshot(entry):
            issues.append("Refresh review and check the changed cue")
        if issues:
            status = "Needs verification"
    if status == "Missing":
        issues.insert(0, "Check the source file and any required rights records")
    elif not issues and status != "Verified":
        if speech:
            issues.append("Verify speaker, script, locale, subtitles and playback in the scene")
        elif cue.get("kind") == "reaction":
            issues.append("Verify timing, repetition and fit with the character in play")
        else:
            issues.append("Verify trigger, timing, variation and in-game mix")
    return status, " · ".join(issues)


def panel(entry):
    cue = record(entry)
    info = labels(entry)
    parts = [f'<p><strong>{info["kind"]}</strong> · {escape(info["tool"])}</p>']
    if "sfx" in entry:
        for key, title in (("speaker", "Character"), ("emotion", "Direction"), ("design", "Sound design")):
            if cue.get(key):
                parts.append(f'<p><strong>{title}</strong> · {escape(cue[key])}</p>')
    if cue.get("reason"):
        parts.append(f'<p><strong>Source choice</strong> · {escape(cue["reason"])}</p>')
    note = entry.get("audio_note")
    if note:
        parts.append(f'<p class="flag">{escape(note)}</p>')
    return "".join(parts)
