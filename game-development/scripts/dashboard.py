"""Render the project's local, offline progress snapshot."""
import json
from collections import defaultdict
from datetime import datetime
from html import escape
from pathlib import Path
from urllib.parse import quote, urlsplit
import os
from tempfile import NamedTemporaryFile
import player_support
import highlights
import algorithms
import architecture
import architecture_page
import playtests
import material_review
import openfx_review
import game_security
import ui_review
import accessibility
import map_review
import map_page
import game_checks
import discovery
import genre_priority
import multiplayer
import multiplayer_page
import discord_community
import asset_library
import game_icons
import shader_lab
import design_system
import palette_review
import palette_page
import showcase
import asset_sources

MARKER = "<!doctype html>\n<!-- game-development dashboard v1 -->"
SHORTCUT = "<!doctype html>\n<!-- game-development shortcut v1 -->"
UNKNOWN = "Not recorded"
STYLE = """
*{box-sizing:border-box}body{margin:0;background:#f3f5f7;color:#172b34;font:16px/1.55 system-ui}
:root{color-scheme:only light;font-variant-numeric:tabular-nums}
main{max-width:1180px;margin:auto;padding:clamp(14px,3vw,36px);overflow-wrap:anywhere}
header{padding:12px 0 20px;border-bottom:1px solid #cbd5dc}
small{font-size:13px;color:#506575}header small{letter-spacing:.05em}
h1,h2,p{margin:0 0 10px}h1{font-size:clamp(26px,3vw,36px)}h2{font-size:17px}
section{padding:clamp(15px,2vw,22px);background:white;border:1px solid #dae2e5;border-radius:8px;min-width:0}
header b{display:inline-block;background:#dcefe9;color:#075b50;padding:4px 10px;border-radius:5px}
nav{display:flex;flex-wrap:wrap;gap:4px;margin:12px 0}
nav a{padding:9px 12px;font-size:14px;font-weight:600;text-decoration:none;border-radius:5px}
nav a:hover,summary:hover{background:#e4eeef}
:focus-visible{outline:3px solid #146bad;outline-offset:2px}
summary{padding:6px 0}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:16px;margin:16px 0}
.row{border-top:1px solid #e1e8eb;padding:12px 0}.row:first-of-type{border:0}
progress{width:100%;accent-color:#08765e;display:block;margin:6px 0}
.flag{color:#a13718}strong{color:#07614e}summary{cursor:pointer}ul{padding-left:22px}
"""


def library(root):
    project = root.parent.parent.resolve()
    docs = {}
    index = root / "library.json"
    if index.is_symlink():
        raise ValueError("Invalid library index")
    groups = json.loads(index.read_text(encoding="utf8")) if index.exists() else {}
    if not isinstance(groups, dict):
        raise ValueError("Expected a category mapping in library.json")
    for category, names in groups.items():
        if not category.strip() or not isinstance(names, list):
            raise ValueError("Expected a category and a list of Markdown paths")
        for name in names:
            if not isinstance(name, str) or Path(name).is_absolute() or ".." in Path(name).parts:
                raise ValueError("Expected a project-relative Markdown path")
            path = project / name
            if (path.suffix.lower() != ".md" or not path.is_file()
                    or path.resolve() != path or path in docs):
                raise ValueError(f"Missing, duplicate or unsupported document: {name}")
            docs[path] = category
    defaults = {"game-design": "Design", "art-direction": "Art", "balance": "Balance",
                "technical-design": "Engineering", "known-issues": "Quality",
                "audit": "Quality", "playtest-results": "Quality", "release-checklist": "Release"}
    for path in root.rglob("*"):
        rel = path.relative_to(root)
        if any(part.startswith(".") for part in rel.parts) or path.is_symlink():
            continue
        if path.is_file() and path.suffix.lower() == ".md":
            category = rel.parts[0] if len(rel.parts) > 1 else defaults.get(path.stem, "Project")
            docs.setdefault(path.resolve(), category)
    grouped = defaultdict(list)
    for path, category in sorted(docs.items()):
        name = os.path.relpath(path, root.resolve()).replace(os.sep, "/")
        body = path.read_text(encoding="utf-8-sig")
        title = next((s[2:].strip() for s in body.splitlines() if s.startswith("# ")), path.stem)
        blocks = []
        fenced = False
        for line in body.splitlines():
            if line.startswith("```"):
                fenced = not fenced
            if not fenced and line.startswith(("# ", "## ", "### ")):
                blocks.append("<b>" + escape(line.split(" ", 1)[1]) + "</b>")
            else:
                blocks.append(escape(line))
        grouped[category].append(
            f'<details class="doc"><summary>{escape(title)} · {escape(name)}</summary>'
            f'<a href="{quote(name)}">Open original</a><pre>' +
            "\n".join(blocks) + "</pre></details>")
    return "".join(f'<details class="row"><summary>{escape(k)} ({len(v)})</summary>'
                   + "".join(v) + "</details>" for k, v in sorted(grouped.items()))


MEDIA = {
    "image": {".png", ".jpg", ".jpeg", ".webp", ".gif", ".apng", ".avif"},
    "audio": {".wav", ".mp3", ".ogg", ".m4a", ".flac", ".opus"},
    "video": {".mp4", ".webm", ".mov"},
}


def preview(root, name):
    if not isinstance(name, str):
        return ""
    rel = Path(name)
    kind = next((k for k, ext in MEDIA.items() if rel.suffix.lower() in ext), None)
    if not kind:
        return ""
    project = root.resolve().parent.parent
    path = project / rel
    if (rel.is_absolute() or ".." in rel.parts or path.resolve() != path
            or not path.is_file() or not path.stat().st_size):
        return '<p class="flag">Preview unavailable</p>'
    url = quote(os.path.relpath(path, root.resolve()).replace(os.sep, "/"))
    label = escape(name)
    if kind == "image":
        player = f'<img loading="lazy" src="{url}" alt="{label}">'
    else:
        player = (f'<{kind} controls preload="none" aria-label="{label}" '
                  f'src="{url}"></{kind}>')
    return f'<figure>{player}<figcaption><a href="{url}">{label}</a></figcaption></figure>'


def gallery(root, items):
    families = defaultdict(list)
    for name, row in sorted(items.items()):
        if not isinstance(row, dict) or not isinstance(row.get("snapshot", {}), dict):
            raise ValueError("Invalid asset snapshot")
        snap = row.get("snapshot", {})
        candidate = preview(root, name)
        evidence = "".join(preview(root, key) for key in row.get("proof", {}))
        if not candidate and not evidence:
            continue
        refs = "".join(preview(root, key) for key in snap.get("references", {}))
        status = row.get("status", UNKNOWN)
        family = snap.get("family", "Other")
        if not isinstance(status, str) or not isinstance(family, str):
            raise ValueError("Invalid family or status")
        color = "" if status == "Verified" else "flag"
        details = (f"<details><summary>Review evidence</summary>{evidence}</details>"
                   if evidence else "")
        families[family].append(
            f'<article class="row"><b>{escape(name)}</b> · '
            f'<strong class="{color}">{escape(status)}</strong>'
            f'<div class="compare"><div>Reference{refs or "<p>No media reference</p>"}</div>'
            f'<div>Candidate{candidate or "<p>See review evidence</p>"}</div></div>'
            f'{details}</article>')
    return "".join(f'<details class="row"><summary>{escape(k)} ({len(v)})</summary>'
                   + "".join(v) + "</details>" for k, v in sorted(families.items()))


def launch_card(label, values):
    if not values:
        return UNKNOWN
    if len(values) != 1:
        return "Check duplicate launch records"
    value = values[0]
    try:
        parsed = urlsplit(value)
        if (parsed.scheme in {"http", "https"}
                and parsed.hostname in {"localhost", "127.0.0.1", "::1"}
                and parsed.username is None and parsed.password is None
                and parsed.port != 0 and not any(c.isspace() for c in value)
                and "\\" not in value):
            return (f'<a href="{escape(value)}" target="_blank" rel="noopener noreferrer">'
                    f'Open {label}</a><br><small>{escape(value)}</small>')
    except ValueError:
        pass
    return escape(value)


def progress_fields(body):
    fields = defaultdict(list)
    for line in body.splitlines():
        key, sep, value = line[2:].partition(":")
        if line.startswith("- ") and sep and value.strip():
            fields[key.strip()].append(value.strip())
    return fields


def render(body, items, documents="", media="", support=("", ""), checks="", priority=""):
    fields = progress_fields(body)

    def field(key, default=UNKNOWN):
        return escape(" · ".join(fields[key]) or default)

    def panel(title, content):
        return f"<section><h2>{title}</h2>{content or UNKNOWN}</section>"

    def entries(key):
        return "".join(f'<div class="row">{escape(v)}</div>' for v in fields[key])

    def bar(done, total):
        return (f'<progress value="{done}" max="{total}"></progress>'
                f'<small>{done}/{total} · {done / total:.0%}</small>')

    milestones, tasks = {}, []
    for line in fields["Milestone"]:
        parts = [part.strip() for part in line.split("|")]
        if len(parts) != 4 or not all(parts) or parts[0] in milestones:
            raise ValueError("Expected unique Milestone: ID | name | goal | exit test")
        milestones[parts[0]] = parts[1:]
    if fields["Active"] and (len(fields["Active"]) != 1 or fields["Active"][0] not in milestones):
        raise ValueError("Active must identify one listed milestone")
    active = next(iter(fields["Active"]), None)
    roadmap = []
    for key, (name, goal, test) in milestones.items():
        marker = " · Current" if key == active else ""
        roadmap.append(f'<div class="row"><strong>{escape(key)} · {escape(name)}{marker}</strong>'
                       f'<div>{escape(goal)}</div><small>Exit: {escape(test)}</small></div>')
    for line in fields["Task"]:
        parts = [part.strip() for part in line.split("|")]
        if len(parts) != 4 or not all(parts) or parts[0] not in milestones:
            raise ValueError("Expected Task: milestone ID | status | action | acceptance test")
        key, status, action, test = parts
        if key == active:
            tasks.append(f'<div class="row"><strong>{escape(status)}</strong> · {escape(action)}'
                         f'<div><small>Check: {escape(test)}</small></div></div>')

    play = launch_card("game", fields["Play"])
    debug = launch_card("debug build", fields["Debug"])
    if fields["Play"] and fields["Play"] == fields["Debug"]:
        debug = "Provide a separate development entry point"
    features = []
    for line in fields["Feature"]:
        parts = [p.strip() for p in line.split("|", 3)]
        if len(parts) < 3:
            raise ValueError("Expected Feature: name | completed/total or ? | status")
        name, count, status = parts[:3]
        meter = "Scope unknown"
        if count != "?":
            done, total = map(int, count.split("/"))
            if not 0 <= done <= total or total <= 0:
                raise ValueError("Invalid feature check count")
            meter = bar(done, total)
        note = escape(parts[3]) if len(parts) == 4 else ""
        features.append(f'<div class="row"><b>{escape(name)}</b> · {escape(status)}'
                        f'<div>{meter}</div>{note}</div>')

    groups = defaultdict(list)
    for path, row in sorted(items.items()):
        if not isinstance(row, dict) or not isinstance(row.get("status"), str):
            raise ValueError("Invalid asset review record")
        groups[row["status"]].append(path)
    assets = ""
    if items:
        assets = bar(len(groups.get("Verified", [])), len(items))
        for status, paths in groups.items():
            color = "" if status == "Verified" else "flag"
            names = "".join(f"<li>{escape(p)}</li>" for p in paths)
            assets += (f'<details><summary class="{color}">{escape(status)} '
                       f'({len(paths)})</summary><ul>{names}</ul></details>')

    title = field("Project", "Game development")
    development = "".join(
        f'<a href="#{anchor}">{label}</a>' for anchor, label in (
            ("systems", "Systems"), ("content-review", "Game data"),
            ("playtest-insights", "Playtest Insights"), ("balance-lab", "Balance Lab"),
            ("principles", "Design principles"),
            ("spatial-audio", "Spatial Audio"),
            ("publishing", "Publishing"), ("marketing", "Marketing"),
            ("operations", "Live operations"), ("candidate", "Release candidate"))
        if f'id="{anchor}"' in checks)
    stamp = datetime.now().astimezone().isoformat(timespec="seconds")
    return f"""{MARKER}
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · Progress</title><style>{STYLE}
{player_support.STYLE if support[1] else ""}
.doc{{padding:8px 0 0 14px}}pre{{white-space:pre-wrap;overflow-wrap:anywhere;font:inherit}}
pre b{{color:#075b50}}a{{color:#075b50}}
#gallery{{margin:16px 0}}.compare{{display:grid;grid-template-columns:1fr 1fr;gap:16px;margin-top:10px}}
#priority{{margin:16px 0;border-left:4px solid #07614e}}#priority table{{width:100%;table-layout:fixed;border-collapse:collapse}}
#priority th,#priority td{{padding:8px;text-align:left;border:1px solid #dae2e5}}#priority th{{background:#f3f5f7}}
#title-screen .grid{{grid-template-columns:repeat(2,minmax(0,1fr))}}
#spatial-audio{{margin:16px 0}}
#spatial-audio table{{width:100%;table-layout:fixed;border-collapse:collapse;margin:16px 0}}
#spatial-audio th,#spatial-audio td{{text-align:right;padding:6px;border-bottom:1px solid #dae2e5}}
#spatial-audio th:first-child{{width:38%;text-align:left}}
#spatial-audio caption{{text-align:left;font-weight:600}}
#spatial-audio h3{{font-size:16px;margin:0}}
#swap-audio{{font:inherit;background:#075b50;color:white;border:0;border-radius:5px;padding:8px 12px;cursor:pointer}}
#spatial-audio .compare{{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:740px){{#spatial-audio .compare{{grid-template-columns:minmax(0,1fr)}}}}
@media(max-width:620px){{#title-screen .grid{{grid-template-columns:minmax(0,1fr)}}}}
.compare>div{{min-width:0}}figure{{margin:8px 0;padding:10px;background:#eef2f4;border-radius:8px}}
figure img,figure video{{display:block;width:100%;height:clamp(150px,26vw,340px);object-fit:contain;background:#dbe3e7}}
figure audio{{width:100%}}figcaption{{font-size:14px;margin-top:6px}}
@media(max-width:620px){{.compare{{grid-template-columns:1fr}}}}
</style></head><body><main id="top">
<header><small>PROJECT SNAPSHOT · {stamp}</small><h1>{title}</h1>
<p>Game version · {field("Version")}</p>
<p>{field("Goal")}</p><b>Stage · {field("Stage")}</b></header>
<nav aria-label="Project sections">{'<a href="#priority">What to build next</a>' if priority else ''}<a href="#roadmap">Roadmap</a><a href="#progress">Progress</a><a href="#issues">Bugs and risks</a>
{'<a href="#checklist">Checklist</a>' if checks else ''}{'<a href="#title-screen">Title screen</a>' if 'id="title-screen"' in checks else ''}<a href="#gallery">Asset gallery</a>
<a href="playtests.html">Playtests</a>
<a href="asset-library.html">Asset Library</a><a href="maps.html">Maps</a><a href="highlights.html">Highlights</a><a href="design-system.html">Design System</a><a href="design-system.html#showcase">Components</a><a href="ui-references.html">UI References</a><a href="ui-inspector.html">UI Inspector</a><a href="accessibility.html">Accessibility</a><a href="multiplayer.html">Multiplayer</a><a href="security.html">Security</a><a href="architecture.html">Architecture</a><a href="algorithms.html">Algorithms</a><a href="shader-lab.html">Shader Lab</a>{support[0]}<a href="#library">Documents</a>
{'<a href="#playable-builds">Playable Builds</a><a href="#quality-review">Quality Review</a><a href="#playtest-evidence">Playtest Evidence</a><a href="#generation-costs">Generation Costs</a>' if 'id="playable-builds"' in checks else ''}
{development}{'<a href="#discord">Discord</a>' if 'id="discord"' in checks else ''}</nav>
{priority}
<div class="grid">{panel("Play game", play)}{panel("Debug mode", debug)}</div>
<div class="grid">{panel("Next action", entries("Next"))}{panel("Open decisions", entries("Decision"))}</div>
<div id="roadmap" class="grid">{panel("Project roadmap", "".join(roadmap))}{panel("Current stage tasks", "".join(tasks))}</div>
{checks}
<div id="progress" class="grid">{panel("Feature checks", "".join(features))}{panel("Asset reviews", assets)}</div>
<div id="issues" class="grid">{panel("Open bugs", entries("Bug"))}{panel("Risks", entries("Risks"))}</div>
{panel("Last test and evidence", field("Last test") + "<br>" + field("Evidence"))}
<small>Recorded status only. Check counts do not imply approval.</small>
<section id="gallery"><h2>Asset gallery</h2>{media or "No media recorded"}<a href="#top">Back to top</a></section>
{support[1]}
<section id="library"><h2>Development documents</h2>{documents or UNKNOWN}<a href="#top">Back to top</a></section>
</main></body></html>"""


def publish(target, text, marker):
    if target.is_symlink() or (target.exists() and not target.read_text(encoding="utf8").startswith(marker)):
        raise ValueError(f"Preserved existing {target}.")
    with NamedTemporaryFile(dir=target.parent, mode="w", encoding="utf8", delete=False) as out:
        temp = Path(out.name)
        try:
            out.write(text)
            out.close()
            temp.replace(target)
        finally:
            temp.unlink(missing_ok=True)


def shortcut(root, fields):
    target = root.parent.parent / "dashboard.html"
    title = escape(" · ".join(fields["Project"]) or target.parent.resolve().name)
    link = "docs/game/dashboard.html"
    publish(target, f"""{SHORTCUT}
<html lang="en"><head><meta charset="utf-8">
<meta http-equiv="refresh" content="0;url={link}">
<title>{title}</title></head><body>
<a href="{link}">Open {title}</a>
<small>{datetime.now().astimezone().isoformat(timespec="microseconds")}</small></body></html>""", SHORTCUT)
    print(target.resolve())


def generate(root, stale=False):
    target = root / "dashboard.html"
    source = root / "progress.md"
    reviews = root / "review.json"
    if any(p.is_symlink() for p in (root.parent, root, source, reviews, target)):
        raise ValueError("Dashboard requires local files without symlinks.")
    if target.exists() and not target.read_text(encoding="utf8").startswith(MARKER):
        raise ValueError("Preserved existing dashboard.html. Resolve the conflict first.")
    data = json.loads(reviews.read_text(encoding="utf8")) if reviews.exists() else {}
    if not isinstance(data, dict) or not isinstance(data.get("items", {}), dict):
        raise ValueError("Invalid review.json")
    items = data.get("items", {})
    body = source.read_text(encoding="utf8")
    support = player_support.panels(root, progress_fields(body))
    library_rows = list(asset_library.load(root, items, stale))
    maps = map_review.inspect(root, stale, library_rows)
    palettes = palette_review.inspect(root, library_rows, maps, stale)
    structure = architecture.inspect(root, stale, library_rows)
    link, page = asset_library.render(root, items, stale, STYLE, preview, maps, library_rows, palettes)
    standards = design_system.inspect(root, stale)
    shared = multiplayer.inspect(root)
    try:
        cards = showcase.inspect(root, standards, game_checks.quality_review.load(root),
                                 game_checks.records(root / "checklist.md"), game_checks.evaluate, stale)
    except ValueError as exc:
        cards = [({}, "", [("showcase.scope", "Check project records", "Missing", str(exc))])]
    notice = asset_sources.notices(root, library_rows, publish)
    if notice:
        page = page.replace("</header>", f"<p>{notice}</p></header>", 1)
        link += " · " + notice
    try:
        plan = discovery.load(root)
        priority = discovery.panel(root, plan, progress_fields(body), shared.human_pending)
    except ValueError as exc:
        priority = f'<section id="priority"><h2>Check discovery.json</h2>{escape(str(exc))}</section>'
    html = render(body, items, library(root), '<p>' + link + '</p>' + gallery(root, items),
                  support, game_checks.panel(root, stale, preview, discord_community.panel, items, standards, cards, shared, palettes, structure), priority)
    try:
        standards, cards = genre_priority.schedule(discovery.load(root), game_checks.quality_review.load(root), standards, cards)
    except ValueError:
        pass  # Keep raw evidence visible when planning records need repair.
    showcase_html = showcase.render(cards, launch_card) + game_icons.gallery(root, library_rows)
    showcase_html += material_review.design(root, library_rows, preview, game_checks.badge, map_page.asset_id)
    showcase_html += openfx_review.gallery(library_rows, game_checks.badge, map_page.asset_id, root)
    showcase_html = palette_page.design(palettes, game_checks.badge) + showcase_html
    publish(root / "multiplayer.html", multiplayer_page.render(shared, STYLE, game_checks.badge), multiplayer_page.MARKER)
    publish(root / "playtests.html", playtests.render(playtests.inspect(root, stale), STYLE, game_checks.badge), playtests.MARKER)
    publish(root / "architecture.html", architecture_page.render(structure, STYLE, game_checks.badge), architecture_page.MARKER)
    publish(root / "security.html", game_security.render(game_security.inspect(root, stale), STYLE,
                                                        game_checks.badge), game_security.MARKER)
    publish(root / "design-system.html", design_system.render(root, standards, STYLE, preview, showcase_html), design_system.MARKER)
    publish(root / "asset-library.html", page, asset_library.MARKER)
    publish(root / "highlights.html", highlights.render(root, stale, STYLE, game_checks.badge, preview), highlights.MARKER)
    publish(root / "maps.html", map_review.MARKER + "\n" + map_page.render(maps, STYLE, game_checks.badge, palettes, library_rows), map_review.MARKER)
    publish(root / "algorithms.html", algorithms.render(root, stale, STYLE, game_checks.badge, library_rows, maps), algorithms.MARKER)
    publish(root / "shader-lab.html", shader_lab.render(root, library_rows, STYLE, game_checks.badge, preview, palettes), shader_lab.MARKER)
    screens = list(ui_review.collect(root, stale))
    publish(root / "accessibility.html", accessibility.render(root, stale, STYLE, game_checks.badge, palettes), accessibility.MARKER)
    for name in ui_review.TITLES:
        fx_html = openfx_review.gallery(library_rows, game_checks.badge, map_page.asset_id, root, True) if name == "ui-inspector" else ""
        marker, content = ui_review.page(root, screens, name, STYLE, game_checks.badge, fx_html)
        publish(root / (name + ".html"), content, marker)
    if stale:
        html = html.replace('<main id="top">', '<main id="top"><p class="flag">Review sync failed. Asset status may be stale.</p>', 1)
    publish(target, html, MARKER)
    print(target)
    return progress_fields(body)
