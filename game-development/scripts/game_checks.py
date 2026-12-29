"""Derive the expected inventory independently of the project's answers."""
from collections import Counter
from html import escape
from pathlib import Path
import asset_library
import highlights
import algorithms
import ui_review
import accessibility
import map_review
from map_page import asset_id
import architecture
import playtests
import game_security
import palette_review
import audio_cues
import godot_assets
import godot_demos
import asset_sources
import title_screen
import quality_review
import readiness
import candidate
import principles
import discovery
import genre_priority
import multiplayer
import spatial_audio
import design_system
import showcase
from evidence import read, assess
import re

REF = Path(__file__).resolve().parents[1] / "references"
STORY = {
    "world": "Establish setting, world rules and continuity.",
    "characters": "Define motivations, relationships and character arcs.",
    "plot": "Connect the central conflict and chapter beats to play.",
    "dialogue": "Review speaker voice, knowledge and dialogue in context.",
    "choices": "Trace decisions, flags and consequences across saves.",
    "endings": "Verify reachable endings and their conditions.",
}
COLORS = {"Missing": "#ad1824", "Planned": "#a14300", "In progress": "#785e00",
          "Needs verification": "#145aab", "Verified": "#07614e", "N/A": "#535e68"}


def records(path):
    result = {}
    for line in read(path).splitlines():
        if line.startswith("- "):
            key, status, note = (v.strip() for v in line[2:].split("|"))
            if key in result:
                raise ValueError(f"Duplicate checklist entry: {key}")
            result[key] = status, note
    return result


def plain(text):
    return re.sub(r"\[([^]]+)\]\([^)]+\)", r"\1", text).replace("**", "")


def tasks(guide):
    sections = re.split(r"^## (.+)$", read(guide), flags=re.M)
    if len(sections) == 1:
        paragraphs = [p.strip() for p in sections[0].split("\n\n")[1:] if p.strip()]
        yield "design", paragraphs[0]
        yield "verification", " ".join(paragraphs[1:])
    else:
        headings = dict(zip(sections[1::2], sections[2::2]))
        for key, title in [("prototype", "First prototype"), ("design", "Design decisions"),
                           ("verification", "Verification")]:
            yield key, headings[title].split("Reference example")[0].strip()


CORE = ("Define the audience,", "Set the smallest playable scope,", "Map action →",
        "Specify goals,", "Walk through launch,", "Map each action to supported devices.",
        "Establish build and run steps,", "Define who owns game state,",
        "Reconcile [test coverage]", "Test the packaged build on target devices,")


def evaluate(root, answer):
    status, note = assess(root, answer)
    return status if status in COLORS else "Missing", note if note != "PENDING" else ""


def audit_result(root, item, answer):
    status, note = evaluate(root, answer)
    if status == "N/A" and item.startswith(CORE):
        return "Missing", "Core check. Record the applicable result."
    return status, note


def inventory(root, stale=False, quality=None, review=None, experiments=None, standards=None, cards=None, shared=None, spatial=None, palettes=None, structure=None, release=True):
    audit = records(root / "audit.md")
    extra = records(root / "checklist.md")
    empty = ("Missing", "")
    for line in read(REF / "workflow/audit.md").splitlines():
        if line.startswith("### "):
            group = line[4:]
        elif line.startswith("- [ ] "):
            yield group, "", plain(line[6:]), *audit_result(root, line[6:], audit.get(line[6:], empty))

    yield from title_screen.rows(root, extra, evaluate)
    yield from accessibility.rows(root, stale)
    regions = map_review.inspect(root, stale)
    if palettes is None:
        palettes = palette_review.inspect(root, list(asset_library.load(root, stale=stale)), regions, stale)
    yield from palettes.checks
    yield from (structure or architecture.inspect(root, stale)).checks()
    for region in regions:
        label = "Editor choice and representative trial" if region["key"] == "editor.selection" else (
            ("LDtk import and traversal · " if "ldtk" in region or "source_error" in region
             else "Layout and traversal · ") + region["key"])
        yield "Maps", "map." + region["key"], label, region["status"], region["note"]
    for key, label, status, note, _, _ in ui_review.collect(root, stale):
        yield "UI Inspector", "ui." + key, label, status, note
    for key, label, status, note, _ in algorithms.inspect(root, stale):
        yield "Algorithms", key, label, status, note
    quality = quality if quality is not None else quality_review.load(root)
    yield from quality_review.rows(root, quality, extra, evaluate)
    review = review or readiness.inspect(root)
    yield from readiness.rows(root, review, quality, extra, evaluate)
    for row in highlights.inspect(root, stale, review.scope, quality)[0]:
        yield "Highlights", *row
    yield from principles.checks(root, principles.load(root) if experiments is None else experiments, evaluate)
    plan = discovery.load(root)
    yield from playtests.inspect(root, stale, plan, quality, review.balance, release)[3]
    shared = shared or multiplayer.inspect(root)
    yield from shared.rows
    spatial = spatial or spatial_audio.inspect(root, review.scope, shared, extra, evaluate)
    yield from spatial.rows
    for row in discovery.checks(root, plan):
        if (shared.human_pending and row[1] in ("discovery.prototype", "discovery.direction")
                and plan.get("verdict") == "advance" and row[3] == "Verified"):
            yield (*row[:3], "Needs verification", "Complete mp.human before confirming the core experience.")
        else:
            yield row
    yield from genre_priority.checks(plan)
    if standards is None:
        standards = design_system.inspect(root, stale)
    yield from design_system.checks(standards)
    if cards is None:
        cards = showcase.inspect(root, standards, quality, extra, evaluate, stale)
    yield from showcase.checks(cards)
    parent = evaluate(root, extra.get("story", empty))
    for key, task in STORY.items():
        key = "story." + key
        answer = evaluate(root, extra.get(key, empty))
        if parent[0] == "N/A" and key not in extra:
            answer = "N/A", "Story — " + parent[1]
        yield "Story", key, task, *answer

    if ((root.parent.parent / "project.godot").is_file()
            or re.search(r"(?im)^- Engine:[ \t]*Godot\b", read(root / "progress.md"))):
        yield ("Godot", "godot.reuse", "Compare native features, direct implementation and reuse",
               *evaluate(root, extra.get("godot.reuse", empty)))
    if (root / "asset-library.json").exists():
        for entry, _, status in asset_library.load(root, stale=stale):
            if "fx_info" in entry:
                yield ("OpenFX", entry["source"], entry["name"] + " · Rights, export and in-game review",
                       status, entry["fx_note"])
                if not asset_sources.field(entry):
                    continue
            if "sprite_snapshot" in entry:
                yield ("Pixel animation", entry["source"], entry["name"] + " · Microsprite source, timing and engine playback",
                       status, entry["sprite_note"])
                if not asset_sources.field(entry):
                    continue
            sound = audio_cues.labels(entry)
            if sound:
                cue = entry.get("sfx", {})
                comparison = "Earshot / Jsfxr audition" if "pixel_ab" in cue else ""
                audio_note = " · ".join(filter(None, (comparison, sound["tool"], sound["delivery"],
                                                     entry["audio_note"])))
            if asset_sources.field(entry):
                task = entry["name"]
                if entry["origin"] == "Sketchfab":
                    task += " · Check model UID, usage rights and in-engine result"
                if entry["origin"] == "GameDev Market":
                    task += " · Check edition, approval, private files and packaged build"
                note = entry["origin_reason"]
                if "surface" in entry:
                    task += " · Material and engine review"
                    note = " · ".join(filter(None, (note, entry["surface"]["note"])))
                if "shader_snapshot" in entry:
                    task += " · Shader Lab · " + entry["shader_review"]
                    note = " · ".join(filter(None, (note, entry["shader_note"])))
                if "icon_snapshot" in entry:
                    task += " · Icon family, states and credits"
                    note = " · ".join(filter(None, (note, entry["icon_note"])))
                kind = godot_assets.label(entry[asset_sources.field(entry)])
                if kind:
                    task += " · Godot " + kind + " · Verify compatibility, export and rollback"
                data = entry[asset_sources.field(entry)]
                if godot_demos.official(data):
                    task += " · Official demo · " + (godot_demos.demo_id(data) or "Identify project")
                    task += " · Verify pinned source, reused files and licenses"
                    task += " · Verify input, visible feedback and boundary result in this build"
                    demo = godot_demos.demo_id(data)
                    if demo:
                        play = godot_demos.playtests()[demo]
                        note += " · Reference screen check only · " + godot_demos.PLAY_MODES[play["mode"]]
                        if play["mode"] != "input":
                            note += " · " + play["result"]
                        note += " · Suggested project test: " + godot_demos.trials()[demo]["test"]
                if sound:
                    note += " · " + sound["kind"] + " · " + audio_note
                yield (entry["origin"], entry["source"], task, status, note)
            elif sound:
                yield ("Game audio", entry["source"], entry["name"] + " · " + sound["kind"],
                       status, audio_note)
            elif "surface" in entry:
                yield ("Materials", entry["source"], entry["name"] + " · Surface and engine review",
                       status, entry["surface"]["note"] or entry["source"])
            elif "shader_snapshot" in entry:
                yield ("Shader Lab", entry["source"], entry["name"] + " · " + entry["shader_review"],
                       status, entry["shader_note"] or entry["source"])
            elif "icon_snapshot" in entry:
                yield ("Icons", entry["source"], entry["name"], status, entry["icon_note"] or entry["source"])
            elif entry.get("planned"):
                yield ("Asset Library", entry["category"], entry["name"], status, entry["source"])

    yield from game_security.inspect(root, stale)[2]
    guides = {p.stem: p for p in (REF / "genres").glob("*.md")}
    genres = genre_priority.genres(root)
    seen = set()
    for genre in genres or ["Unspecified"]:
        if genre == "custom":
            yield from readiness.custom(root, review, extra, evaluate)
            continue
        if genre not in guides:
            yield "Genre", "", genre, "Missing", "Confirm the genre and use a guide ID in progress.md."
            continue
        for suffix, text in tasks(guides[genre]):
            task = plain(text)
            if task in seen:
                continue
            seen.add(task)
            key = genre + "." + suffix
            yield "Genre · " + genre, key, task, *evaluate(root, extra.get(key, empty))


def require(root):
    pending = [key or task for _, key, task, status, _ in inventory(root, release=True)
               if status not in ("Verified", "N/A")]
    if pending:
        raise ValueError(f"{len(pending)} unresolved checklist items. See dashboard.html. First: {pending[0]}")


def badge(status, count=""):
    color = "#535e68" if status == "Later" else COLORS[status]
    return f'<b style="color:{color}">● {status} {count}</b>'


def panel(root, stale=False, preview=None, community=None, items=None, standards=None, cards=None, shared=None, palettes=None, structure=None):
    groups = {}
    counts = Counter()
    try:
        quality = quality_review.load(root)
        review = readiness.inspect(root)
        experiments = principles.load(root)
        shared = shared or multiplayer.inspect(root)
        spatial = spatial_audio.inspect(root, review.scope, shared, records(root / "checklist.md"), evaluate)
        if standards is None:
            standards = design_system.inspect(root, stale)
        if cards is None:
            cards = showcase.inspect(root, standards, quality, records(root / "checklist.md"), evaluate, stale)
        standards, cards = genre_priority.schedule(discovery.load(root), quality, standards, cards)
        rows = list(inventory(root, stale, quality, review, experiments, standards, cards, shared, spatial, palettes, structure, release=False))
    except ValueError as error:
        return (f'<section id="checklist"><h2>Development checklist</h2>{badge("Missing")} '
                f'Fix checklist records: {escape(str(error))}</section>'
                + (community(root, True, items, 1) if community else ""))
    for group, key, task, status, note in rows:
        counts[status] += 1
        code = f'<code>{escape(key)}</code>'
        if group in ("Materials", "OpenFX"):
            code = f'<a href="asset-library.html#{asset_id(key)}">{code}</a>'
        if group == "Playtests":
            code = f'<a href="playtests.html#{key}">{code}</a>'
        if group == "Security":
            code = f'<a href="security.html#{key}">{code}</a>'
        if group == "Architecture":
            anchor = "" if key == "architecture.record" else "#system-" + key.split(".", 1)[1]
            code = f'<a href="architecture.html{anchor}">{code}</a>'
        groups.setdefault(group, []).append((status,
            f'<div class="row">{badge(status)} {code} {escape(task)}'
            f'<div>{escape(note)}</div></div>'))
    required = sum(counts.values()) - counts["N/A"]
    displayed = (*COLORS, "Later")
    summary = " · ".join(badge(s, counts[s]) for s in displayed if counts[s])
    html = [f'<section id="checklist" style="overflow-wrap:anywhere"><h2>Development checklist</h2>'
            f'<p>{counts["Verified"]} / {required - counts["Later"]} applicable checks verified</p><p>{summary}</p>']
    for group, entries in groups.items():
        totals = Counter(status for status, _ in entries)
        labels = " · ".join(badge(s, totals[s]) for s in displayed if totals[s])
        html.append(f'<details class="row"><summary>{escape(group)} · {labels}</summary>'
                    + "".join(row for _, row in entries) + "</details>")
    result = "".join(html) + "</section>"
    if preview:
        result += title_screen.panel(root, records(root / "checklist.md"), evaluate, badge, preview)
        result += quality_review.panel(root, quality, preview)
        result += spatial_audio.panel(root, spatial, badge, preview)
        result += readiness.panel(review, rows, badge)
        result += principles.panel(experiments, rows, badge)
        result += candidate.panel(root, quality, review.scope, required - counts["Verified"], badge)
    if community:
        result += community(root, stale, items, required - counts["Verified"])
    return result
