"""Use the same production record for the library, review snapshot and checklist."""
from html import escape
import json
import math
import hashlib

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
        for key in ("pixel_ab", "jsfxr"):
            if key in cue and not isinstance(cue[key], dict):
                raise ValueError(f"Expected an SFX object: {key}")
    for key in ("tool", "reason", "speaker", "emotion", "design"):
        if key in cue and not isinstance(cue[key], str):
            raise ValueError(f"Expected audio text: {key}")
    if type(cue.get("temporary", False)) is not bool:
        raise ValueError("Expected boolean temporary flag")


def snapshot(entry):
    cue = record(entry)
    comparisons = ("takes",) if "voice" in entry else ("variants", "layers")
    result = {k: v for k, v in cue.items() if k not in comparisons}
    if "audition_hashes" in entry:
        result["audition_hashes"] = entry["audition_hashes"]
    return result


def labels(entry):
    cue = record(entry)
    if cue is None:
        return {}
    speech = "voice" in entry
    kind = "Dialogue" if speech else (
        "Wordless reaction" if cue.get("kind") == "reaction" else "Sound effect")
    tool = cue.get("tool", "").strip()
    if tool.casefold() == "jsfxr":
        tool = "Jsfxr"
    delivery = ""
    if not speech and tool == "Jsfxr":
        mode = cue.get("jsfxr", {}).get("mode", "wav")
        delivery = ("WAV master" if mode == "wav" else
                    "Runtime synthesis · WAV preview" if mode == "runtime" else "Unknown playback mode")
    return dict(kind=kind, tool=tool if meaningful(tool) else "Unrecorded", delivery=delivery,
                default="Mirli" if speech else "Earshot",
                speaker=cue.get("speaker", "").strip(), locale=cue.get("locale", "") if speech else "")


def audition_hashes(cue, local_file):
    variants = cue.get("variants", {})
    if not isinstance(variants, dict):
        raise ValueError("Expected named SFX variants")
    hashes = {}
    for name in ("Earshot", "Jsfxr"):
        path = variants.get(name)
        if not isinstance(path, str) or not path.lower().endswith(".wav"):
            continue
        source = local_file(path)
        if source:
            digest = hashlib.sha256()
            with source.open("rb") as stream:
                for block in iter(lambda: stream.read(65536), b""):
                    digest.update(block)
            hashes[name] = digest.hexdigest()
    return hashes


def pixel_checks(cue, tool, hashes, source):
    if "pixel_ab" in cue:
        ab = cue["pixel_ab"]
        if len(set(hashes.values())) != 2:
            yield "Attach two distinct Earshot and Jsfxr WAVs"
        if ab.get("choice") not in ("Earshot", "Jsfxr") or not meaningful(ab.get("approval")):
            yield "Record the owner's listening choice"
        elif ab["choice"].casefold() != tool.casefold():
            yield "Match the master to the owner's choice"
    if tool != "Jsfxr":
        return
    recipe = cue.get("jsfxr", {})
    mode = recipe.get("mode", "wav")
    if not source.lower().endswith(".wav"):
        yield "Attach a WAV preview" if mode == "runtime" else "Attach a WAV master"
    if mode == "runtime":
        for key, message in (
                ("benefit", "Explain the benefit over WAV playback"),
                ("runtime_approval", "Record separate owner approval for runtime synthesis"),
                ("mapping", "Describe how gameplay controls synthesis"),
                ("playback", "Record in-game runtime playback evidence")):
            if not meaningful(recipe.get(key)):
                yield message
    elif mode != "wav":
        yield "Choose wav or runtime playback"
    if "pixel_ab" not in cue and not meaningful(recipe.get("approval")):
        yield "Reference the approved Jsfxr sound family"
    if not all(meaningful(recipe.get(k)) for k in ("version", "preset")):
        yield "Record Jsfxr version and starting preset"
    params = recipe.get("params")
    if not isinstance(params, dict) or not all(
            type(params.get(k)) in (float, int) and math.isfinite(params[k])
            for k in ("wave_type", "p_base_freq", "p_env_attack", "p_env_sustain", "p_env_decay")):
        yield "Save Jsfxr waveform, frequency and envelope settings"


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
    elif speech and tool.casefold() in ("earshot", "jsfxr"):
        issues.append(f"Use the actual speech source. {tool} cannot synthesize dialogue")
    elif tool.casefold() != expected.casefold() and not meaningful(cue.get("reason")):
        issues.append("Explain the alternative to " + expected)
    if not speech:
        issues.extend(pixel_checks(cue, tool, entry.get("audition_hashes", {}), entry["source"]))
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
        if "pixel_ab" in cue:
            ab = cue["pixel_ab"]
            choice = ab.get("choice") or "Awaiting owner"
            parts.append(f'<p><strong>Earshot vs Jsfxr</strong> · {escape(str(choice))}</p>')
            if ab.get("approval"):
                parts.append(f'<p>{escape(str(ab["approval"]))}</p>')
        if info["tool"] == "Jsfxr":
            parts.append(f'<p><strong>Delivery</strong> · {info["delivery"]}</p>')
            recipe = cue.get("jsfxr", {})
            parts.append('<details><summary>Jsfxr settings</summary><pre>' +
                         escape(json.dumps(recipe, ensure_ascii=False, indent=2, sort_keys=True)) +
                         '</pre></details>')
        for key, title in (("speaker", "Character"), ("emotion", "Direction"), ("design", "Sound design")):
            if cue.get(key):
                parts.append(f'<p><strong>{title}</strong> · {escape(cue[key])}</p>')
    if cue.get("reason"):
        parts.append(f'<p><strong>Source choice</strong> · {escape(cue["reason"])}</p>')
    note = entry.get("audio_note")
    if note:
        parts.append(f'<p class="flag">{escape(note)}</p>')
    return "".join(parts)
