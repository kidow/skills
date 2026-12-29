"""Offline library of reviewed files and owner-designated deliverables."""
import json
import math
import asset_sources
import audio_cues
import game_icons
import map_page
import material_review
import microsprite
import openfx_review
import palette_page
import shader_lab
import algorithms
import godot_assets
import godot_demos
from html import escape
from pathlib import Path
from urllib.parse import quote

MARKER = "<!doctype html>\n<!-- game-development asset library v1 -->"
CATEGORIES = ("Characters", "Monsters", "Animations", "VFX", "Environments",
              "Items", "UI", "Icons", "Shaders", "Audio", "Voices", "3D Models", "Materials", "Other")


def validate_voice(entry):
    voice = entry["voice"]
    if entry["category"] != "Voices" or not isinstance(voice, dict):
        raise ValueError("Voice metadata requires the Voices category and a voice object")
    for key in ("line", "speaker", "locale", "text", "emotion"):
        if not isinstance(voice.get(key), str) or not voice[key].strip():
            raise ValueError(f"Missing voice field: {key}")
    for key in ("original", "context", "profile", "reference"):
        if key in voice and not isinstance(voice[key], str):
            raise ValueError(f"Expected voice text: {key}")
    return voice["line"], voice["locale"]


def local(root, name):
    if not isinstance(name, str) or not name or "\0" in name:
        raise ValueError("Expected a project-relative asset path")
    rel = Path(name)
    path = root.parent.parent.resolve() / rel
    if rel.is_absolute() or ".." in rel.parts or path.resolve() != path:
        raise ValueError(f"Unsafe asset path: {name}")
    return path if path.is_file() and path.stat().st_size else None


def load(root, items=None, stale=False, shader_history=None):
    path = root / "asset-library.json"
    if path.is_symlink():
        raise ValueError("Use a local asset-library.json")
    entries = json.loads(path.read_text(encoding="utf8")) if path.exists() else []
    if not isinstance(entries, list):
        raise ValueError("Expected an asset library list")
    if items is None:
        review = root / "review.json"
        if review.is_symlink():
            raise ValueError("Use a local review.json")
        items = json.loads(review.read_text(encoding="utf8")).get("items", {}) if review.exists() else {}
    indexed = {}
    lines = set()
    for entry in entries:
        if not isinstance(entry, dict) or not isinstance(entry.get("name"), str) or not entry["name"].strip():
            raise ValueError("Each library entry needs a name")
        source = entry.get("source")
        exists = local(root, source)
        if type(entry.get("planned", False)) is not bool:
            raise ValueError("Expected boolean planned flag")
        if source in indexed or entry.get("category") not in CATEGORIES:
            raise ValueError(f"Duplicate source or unknown category: {source}")
        entry.pop("surface", None)
        entry.pop("material_snapshot", None)
        entry.pop("sprite_snapshot", None)
        entry.pop("fx_info", None)
        entry.pop("fx_snapshot", None)
        if exists or "openfx" in entry or "microsprite" in entry or entry.get("planned") or "palette" in entry or asset_sources.field(entry) or entry["category"] in ("Icons", "Shaders", "Materials"):
            audio_cues.validate(entry)
            if "voice" in entry:
                key = validate_voice(entry)
                if key in lines:
                    raise ValueError(f"Duplicate dialogue line and locale: {key}")
                lines.add(key)
            indexed[source] = entry
    for source, row in sorted(items.items()):
        if source not in indexed and row.get("status") != "Removed" and local(root, source):
            family = row.get("snapshot", {}).get("family", "")
            category = next((c for c in CATEGORIES if c.lower() == family.lower()), "Other")
            # Individual channels in a review family are not independent surface records.
            if category == "Materials":
                category = "Other"
            indexed[source] = dict(name=Path(source).stem, source=source, category=category)
    game_icons.prepare(root, indexed.values(), stale)
    systems = None
    fx_refs = None
    rules, material_hashes = None, {}
    for source, entry in indexed.items():
        row = items.get(source, {})
        status = "Missing" if not local(root, source) else (
            "Verified" if not stale and row.get("status") == "Verified" else "Needs verification")
        field = asset_sources.field(entry)
        if field:
            status, reason = asset_sources.assess(root, entry, row, status)
            entry = dict(entry, origin_reason=reason, origin=asset_sources.provider(entry[field]))
        if audio_cues.record(entry) is not None:
            if "pixel_ab" in entry.get("sfx", {}):
                hashes = audio_cues.audition_hashes(entry["sfx"], lambda name: local(root, name))
                entry = dict(entry, audition_hashes=hashes)
            status, note = audio_cues.assess(entry, row, status)
            entry = dict(entry, audio_note=note)
        if "icon_snapshot" in entry:
            if status == "Verified" and row.get("snapshot", {}).get("icon") != entry["icon_snapshot"]:
                entry["icon_note"] += " · Review changed icon"
            if entry["icon_note"] and status == "Verified":
                status = "Needs verification"
        if entry["category"] in ("Shaders", "Materials") and systems is None:
            systems = {r[0][4:] for r in algorithms.inspect(root, stale) if r[0] != "alg.scope"}
        if entry["category"] == "Materials":
            if rules is None:
                rules = material_review.baselines(root, stale)
            status = material_review.assess(root, entry, row, status, rules, indexed, systems, material_hashes)
        if entry["category"] == "Shaders":
            prior = shader_history.get(source, {}) if shader_history is not None else row
            status = shader_lab.assess(root, entry, prior, status, systems)
        if "microsprite" in entry and not (entry.get("planned") and status == "Missing"):
            status, entry["sprite_note"] = microsprite.assess(root, entry, row, status, local)
        if "openfx" in entry and not (entry.get("planned") and status == "Missing"):
            if fx_refs is None:
                fx_refs = openfx_review.dependencies(root, stale)
            status, entry["fx_note"] = openfx_review.assess(root, entry, row, status, local, fx_refs)
        yield entry, row, status


def mesh(path):
    if not path or path.suffix.lower() != ".obj" or path.stat().st_size > 1000000:
        return None
    vertices, faces = [], []
    try:
        for line in path.read_text(encoding="utf8").splitlines():
            parts = line.partition("#")[0].split()
            if not parts:
                continue
            if parts[0] == "v":
                xyz = list(map(float, parts[1:4]))
                if len(xyz) != 3 or not all(math.isfinite(v) for v in xyz):
                    return None
                vertices.append(xyz)
            if parts[0] == "f":
                face = [int(token.split("/")[0]) for token in parts[1:]]
                if len(face) < 3 or any(not i or abs(i) > len(vertices) for i in face):
                    return None
                faces.append([i-1 if i > 0 else len(vertices)+i for i in face])
            if len(vertices) > 8000 or len(faces) > 5000:
                return None
    except ValueError:
        return None
    return [vertices, faces] if faces else None


def player(entry):
    clips = entry.get("clips", [])
    if not clips:
        return ""
    for clip in clips:
        if (not isinstance(clip, dict) or not isinstance(clip.get("name"), str)
                or any(type(clip.get(k)) is not int or not 1 <= clip[k] <= 8192
                       for k in ("width", "height", "count", "fps"))
                or type(clip.get("start")) is not int or clip["start"] < 0):
            raise ValueError(f"Invalid sprite clip for {entry['name']}")
    return f"""<div class="sprite" data-clips="{escape(json.dumps(clips))}">
    <canvas aria-label="Sprite animation"></canvas><div class="tools">
    <select aria-label="Motion"></select><button>Play</button><button>Previous frame</button>
    <button>Next frame</button><select aria-label="Playback speed">
    <option value=".25">¼×</option><option value=".5">½×</option>
    <option value="1" selected>1×</option><option value="2">2×</option></select>
    <output></output></div></div>"""


def sound_panel(root, cue, preview):
    if not isinstance(cue, dict):
        raise ValueError("Expected an SFX record")
    parts = ['<div class="sfx">']
    for key, title in (("trigger", "Trigger"), ("behavior", "Playback")):
        value = cue.get(key, "")
        if not isinstance(value, str) or (key == "trigger" and not value.strip()):
            raise ValueError(f"Invalid SFX {key}")
        if value:
            parts.append(f"<p><strong>{title}</strong> · {escape(value)}</p>")
    for key, title in (("variants", "Compare variations"), ("layers", "Listen to individual layers")):
        tracks = cue.get(key, {})
        if not isinstance(tracks, dict):
            raise ValueError(f"Expected named SFX {key}")
        if tracks:
            if key == "variants" and "pixel_ab" in cue:
                title = "Compare Earshot and Jsfxr"
            parts.append(f"<details><summary>{title} ({len(tracks)})</summary>")
            for label, path in tracks.items():
                if not label.strip():
                    raise ValueError("Expected a track name")
                media = preview(root, path) if local(root, path) else ""
                if "<audio " not in media:
                    media = '<p class="flag">Audio unavailable</p>'
                parts.append(f"<div>{escape(label)}{media}</div>")
            parts.append("</details>")
    return "".join(parts) + "</div>"


def voice_panel(root, voice, preview):
    parts = ['<div class="voice">']
    for key, label in (("speaker", "Speaker"), ("locale", "Language"), ("line", "Line"),
                       ("profile", "Voice profile"), ("emotion", "Direction"),
                       ("context", "Scene"), ("original", "Original"), ("text", "Script")):
        if voice.get(key):
            parts.append(f"<p><strong>{label}</strong> · {escape(voice[key])}</p>")
    tracks = voice.get("takes", {})
    if not isinstance(tracks, dict):
        raise ValueError("Expected named voice takes")
    samples = list(tracks.items())
    if voice.get("reference"):
        samples.insert(0, ("Approved reference", voice["reference"]))
    if samples:
        parts.append("<details><summary>Compare voices</summary>")
        for label, path in samples:
            media = preview(root, path) if local(root, path) else ""
            if "<audio " not in media:
                media = '<p class="flag">Audio unavailable</p>'
            parts.append(f"<div>{escape(label)}{media}</div>")
        parts.append("</details>")
    return "".join(parts) + "</div>"


def card(root, entry, row, status, preview, maps=(), palettes=None):
    source = entry["source"]
    snap = row.get("snapshot", {})
    category = escape(entry["category"])
    family = escape(snap.get("family", ""))
    name = escape(entry["name"])
    note = escape(entry.get("notes", ""))
    candidate = preview(root, source) if local(root, source) else ""
    if "surface" in entry:
        candidate = material_review.card(root, entry, preview, map_page.asset_id(source))
    if "shader_snapshot" in entry:
        candidate += shader_lab.summary(entry)
        for key in ("before", "after"):
            candidate += preview(root, entry["shader"].get(key))
    if "icon_snapshot" in entry:
        candidate += game_icons.panel(root, entry)
    controls = player(entry) if candidate and "<img " in candidate else ""
    if controls:
        candidate = controls + "<details open><summary>Sprite sheet</summary>" + candidate + "</details>"
    if "sprite_snapshot" in entry:
        spec = entry["microsprite"]
        candidate += "<p><strong>Microsprite</strong> · " + escape(entry["sprite_note"]) + "</p>"
        if isinstance(spec, dict):
            candidate += "".join(f"<p>{key.title()} · {escape(str(spec[key]))}</p>"
                                 for key in ("project", "resource", "anchor", "actions", "engine_test") if key in spec)
    if "fx_info" in entry:
        candidate += openfx_review.card(entry, map_page.asset_id(source))
    obj = entry.get("obj", source if source.lower().endswith(".obj") else None)
    if obj:
        geometry = mesh(local(root, obj))
        candidate += (f'<div class="model" data-mesh="{json.dumps(geometry)}">'
                      '<canvas width="560" height="360" aria-label="Geometry preview"></canvas>'
                      '<div class="tools"><label>Rotate <input type="range" min="-180" max="180"></label>'
                      '<label>Zoom <input type="range" min="25" max="250" value="100"></label>'
                      '<label><input type="checkbox"> Wireframe</label></div></div>'
                      if geometry else '<p class="flag">OBJ preview unavailable. Check export limits.</p>')
    audio = audio_cues.labels(entry)
    if audio:
        candidate += audio_cues.panel(entry)
    if "sfx" in entry:
        candidate += sound_panel(root, entry["sfx"], preview)
    voice = entry.get("voice", {})
    if voice:
        candidate += voice_panel(root, voice, preview)
    related = entry.get("related", [])
    if not isinstance(related, list):
        raise ValueError("Expected a list of related media")
    for path in related:
        local(root, path)
        candidate += preview(root, path)
    proof = "".join(preview(root, p) for p in row.get("proof", {}) if p not in related)
    refs = "".join(preview(root, p) for p in snap.get("references", {}))
    if proof or refs:
        candidate += f"<details><summary>Review evidence and references</summary>{proof}{refs}</details>"
    label = escape(source)
    origin = "Other"
    field = asset_sources.field(entry)
    if field:
        origin = "Adopted"
        candidate += (f'<p>{escape(entry["origin_reason"])}</p><details open><summary>Original and rights</summary>'
                      + asset_sources.panel(root, entry[field], preview) + "</details>")
    if local(root, source):
        label = f'<a href="../../{quote(source)}">{label}</a>'
    if palettes and source in palettes.assets:
        info = palettes.assets[source]
        candidate += palette_page.asset(info)
        if info["status"] == "Missing":
            status = "Missing"
    for region in maps:
        key = region["key"]
        layers = region.get("ldtk", {}).get("assets", {}).get(entry["source"], [])
        detail = " · LDtk · " + escape(", ".join(layers)) if layers else ""
        candidate += f'<p>Used in <a href="maps.html#map-{key}">{key}</a>{detail} · {escape(region["status"])}</p>'
    return f"""<section id="{map_page.asset_id(source)}" data-origin="{origin}" data-category="{category}" data-status="{status}"
    data-purpose="{escape(entry["icon"].get("purpose", "")) if "icon_snapshot" in entry else ""}"
    data-provider="{escape(entry.get('origin', ''))}" data-godot="{godot_assets.label(entry[field]) if field else ''}"
    data-demo="{escape(godot_demos.topic(entry[field])) if field else ''}"
    data-trial="{godot_demos.mode(entry[field]) if field else ''}"
    data-play="{godot_demos.play_mode(entry[field]) if field else ''}"
    data-kind="{escape(audio.get('kind', ''))}" data-tool="{escape(audio.get('tool', ''))}"
    data-speaker="{escape(audio.get('speaker', ''))}" data-locale="{escape(voice.get('locale', ''))}">
    <small>{category} · {family}</small><h2>{name}</h2><b>● {status}</b>
    <p>{note}</p>{candidate}<small>{label}</small></section>"""


def render(root, items, stale, style, preview, maps=(), rows=None, palettes=None):
    if rows is None:
        rows = list(load(root, items, stale))
    usage = {}
    for region in maps:
        sources = list(region.get("item", {}).get("assets", []))
        sources.extend(region.get("ldtk", {}).get("assets", {}))
        for source in dict.fromkeys(sources):
            usage.setdefault(source, []).append(region)
    cards = "".join(card(root, *r, preview, usage.get(r[0]["source"], ()), palettes) for r in rows)
    options = "".join(f'<option>{c}</option>' for c in CATEGORIES
                      if any(e["category"] == c for e, _, _ in rows))
    filters = ""
    options_list = asset_sources.shortlist(root)
    shortlist = asset_sources.candidates(root, preview, options_list)
    providers = {asset_sources.provider(r) for r in options_list}
    providers.update(e["origin"] for e, _, _ in rows if asset_sources.field(e))
    if providers:
        filters = ('<select data-field="origin" aria-label="Origin"><option value="">All origins</option>'
                   '<option>Adopted</option><option>Shortlist</option><option>Other</option></select>'
                   '<select data-field="provider" aria-label="Provider"><option value="">All providers</option>'
                   + "".join(f'<option>{escape(p)}</option>' for p in sorted(providers)) + "</select>")
    kinds = {godot_assets.label(r) for r in options_list}
    kinds.update(godot_assets.label(e[asset_sources.field(e)]) for e, _, _ in rows if asset_sources.field(e))
    if any(kinds):
        filters += ('<select data-field="godot" aria-label="Godot type"><option value="">All Godot types</option>'
                    + "".join(f"<option>{kind}</option>" for kind in sorted(kinds) if kind) + "</select>")
    topics = {godot_demos.topic(r) for r in options_list}
    topics.update(godot_demos.topic(e[asset_sources.field(e)]) for e, _, _ in rows if asset_sources.field(e))
    if any(topics):
        filters += ('<select data-field="demo" aria-label="Official Godot demo topic"><option value="">All demo topics</option>'
                    + "".join(f'<option value="{escape(t)}">{escape(t.title())}</option>'
                              for t in sorted(topics) if t) + "</select>")
    sources = [*options_list, *(e[asset_sources.field(e)] for e, _, _ in rows if asset_sources.field(e))]
    for field, label, getter, labels in (
            ("play", "Screen checks", godot_demos.play_mode, godot_demos.PLAY_MODES),
            ("trial", "Reference trials", godot_demos.mode, godot_demos.MODES)):
        modes = {getter(source) for source in sources}
        if any(modes):
            filters += (f'<select data-field="{field}" aria-label="{label}"><option value="">All {label.lower()}</option>'
                        + "".join(f'<option value="{k}">{title}</option>'
                                  for k, title in labels.items() if k in modes) + "</select>")
    purposes = sorted({e["icon"]["purpose"] for e, _, _ in rows if "icon_snapshot" in e and e["icon"].get("purpose")})
    if purposes:
        filters += ('<select data-field="purpose" aria-label="Icon purpose"><option value="">All icon purposes</option>'
                    + "".join(f'<option>{escape(v)}</option>' for v in purposes) + "</select>")
    sounds = [audio_cues.labels(e) for e, _, _ in rows]
    for key, label in (("kind", "audio types"), ("tool", "audio tools"),
                       ("speaker", "speakers"), ("locale", "languages")):
        values = sorted({s[key] for s in sounds if s.get(key)})
        if values:
            filters += (f'<select data-field="{key}" aria-label="Filter by {label}">'
                        f'<option value="">All {label}</option>'
                        + "".join(f'<option value="{escape(v)}">{escape(v)}</option>' for v in values)
                        + "</select>")
    script = Path(__file__).with_name("asset_library.js").read_text(encoding="utf8")
    missing = sum(s == "Missing" for _, _, s in rows)
    link = f'<a href="asset-library.html">Asset Library · {len(rows)} assets · {missing} missing</a>'
    return link, f"""{MARKER}
<html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Asset Library</title><style>{style}
.tools{{display:flex;gap:8px;flex-wrap:wrap;align-items:center;margin:12px 0}}
button,select,input{{max-width:100%;font:inherit;padding:5px;border:1px solid #acbdc5;border-radius:5px;background:white;color:inherit}}
button,select{{cursor:pointer}}button:hover{{background:#e4eeef}}
section[data-status=Missing] b{{color:#ad1824}}section[data-status=Verified] b{{color:#07614e}}
b,a{{color:#145aab}}figure{{margin:8px 0}}figcaption{{font-size:12px}}
video,img,canvas,audio{{width:100%;max-height:310px;object-fit:contain}}
canvas,img,video{{background:#eef2f4;border-radius:6px}}.sprite canvas{{height:240px;image-rendering:pixelated}}
.grid{{align-items:start}}summary{{font-weight:600}}
.surface-grid{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,130px),1fr));gap:10px;margin-top:8px;overflow-wrap:anywhere}}
.surface-grid img{{aspect-ratio:1;object-fit:contain}}
section[data-trial]:not([data-trial=""]) details{{overflow-wrap:anywhere}}
</style><main><header><a href="dashboard.html#gallery">← Dashboard</a> · <a href="architecture.html">Architecture</a><h1>Asset Library</h1>
{'<p class="flag">Review sync failed. Refresh before relying on status.</p>' if stale else ''}
<div class="tools"><input type="search" aria-label="Search assets" placeholder="Search assets">
<select aria-label="Category"><option value="">All categories</option>{options}</select>
<select aria-label="Status"><option value="">All statuses</option><option>Missing</option>
<option>Needs verification</option><option>Verified</option></select>
{filters}<output aria-live="polite"></output></div></header>
<div class="grid">{cards}</div>{shortlist}<p id="empty">No matching assets.</p></main><script>{script}</script></html>"""
