"""Derive the expected inventory independently of the project's answers."""
from collections import Counter
from html import escape
from pathlib import Path
import hashlib
import asset_library
import title_screen
import quality_review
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


def read(path):
    if path.is_symlink():
        raise ValueError(f"Expected local checklist file: {path}")
    return path.read_text(encoding="utf8") if path.exists() else ""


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


def evaluate(root, answer):
    status, note = answer
    if status == "Verified" and " @sha256:" in note:
        note, *sources = note.split(" @sha256:")
        for source in sources:
            digest, _, name = source.partition(":")
            base = root.parent.parent.resolve()
            path = base / name
            if (not name or Path(name).is_absolute() or base not in path.resolve().parents
                    or path.is_symlink() or not path.is_file()):
                return "Needs verification", "Check source: " + name
            sha = hashlib.sha256()
            with path.open("rb") as stream:
                for chunk in iter(lambda: stream.read(65536), b""):
                    sha.update(chunk)
            if digest != sha.hexdigest():
                return "Needs verification", "Changed source: " + name
    if status in ("Verified", "N/A"):
        if not any(c.isalnum() for c in note) or note.upper() in {
                "TODO", "TBD", "PENDING", "NONE", "N/A", "NA", "SKIP", "UNKNOWN"}:
            return "Missing", "Supply evidence or an exclusion reason."
        if note.startswith("file:"):
            path = root.parent.parent / note[5:].strip()
            if status == "N/A":
                return "Missing", "Explain the exclusion."
            if not path.is_file() or not path.stat().st_size:
                return "Needs verification", "Missing evidence: " + note
    return status if status in COLORS else "Missing", note if note != "PENDING" else ""


def inventory(root, stale=False, quality=None):
    audit = records(root / "audit.md")
    extra = records(root / "checklist.md")
    empty = ("Missing", "")
    for line in read(REF / "workflow/audit.md").splitlines():
        if line.startswith("### "):
            group = line[4:]
        elif line.startswith("- [ ] "):
            yield group, "", plain(line[6:]), *evaluate(root, audit.get(line[6:], empty))

    yield from title_screen.rows(root, extra, evaluate)
    yield from quality_review.rows(root, quality if quality is not None else quality_review.load(root),
                                   extra, evaluate)
    parent = evaluate(root, extra.get("story", empty))
    for key, task in STORY.items():
        key = "story." + key
        answer = evaluate(root, extra.get(key, empty))
        if parent[0] == "N/A" and key not in extra:
            answer = "N/A", "Story — " + parent[1]
        yield "Story", key, task, *answer

    if (root / "asset-library.json").exists():
        for entry, _, status in asset_library.load(root, stale=stale):
            if entry.get("planned"):
                yield ("Asset Library", entry["category"], entry["name"], status, entry["source"])

    guides = {p.stem: p for p in (REF / "genres").glob("*.md")}
    names = re.findall(r"^- Genre:[ \t]*(.*)$", read(root / "progress.md"), re.M)
    genres = dict.fromkeys(re.sub(r"[\s_]+", "-", g.strip().lower())
                           for g in re.split(r"[,/+]", ",".join(names)) if g.strip())
    seen = set()
    for genre in genres or ["Unspecified"]:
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
    pending = [key or task for _, key, task, status, _ in inventory(root)
               if status not in ("Verified", "N/A")]
    if pending:
        raise ValueError(f"{len(pending)} unresolved checklist items. See dashboard.html. First: {pending[0]}")


def badge(status, count=""):
    return f'<b style="color:{COLORS[status]}">● {status} {count}</b>'


def panel(root, stale=False, preview=None, community=None, items=None):
    groups = {}
    counts = Counter()
    try:
        quality = quality_review.load(root)
        rows = list(inventory(root, stale, quality))
    except ValueError as error:
        return (f'<section id="checklist"><h2>Development checklist</h2>{badge("Missing")} '
                f'Fix checklist records: {escape(str(error))}</section>'
                + (community(root, True, items, 1) if community else ""))
    for group, key, task, status, note in rows:
        counts[status] += 1
        groups.setdefault(group, []).append((status,
            f'<div class="row">{badge(status)} <code>{escape(key)}</code> {escape(task)}'
            f'<div>{escape(note)}</div></div>'))
    required = sum(counts.values()) - counts["N/A"]
    summary = " · ".join(badge(s, counts[s]) for s in COLORS if counts[s])
    html = [f'<section id="checklist" style="overflow-wrap:anywhere"><h2>Development checklist</h2>'
            f'<p>{counts["Verified"]} / {required} applicable checks verified</p><p>{summary}</p>']
    for group, rows in groups.items():
        totals = Counter(status for status, _ in rows)
        labels = " · ".join(badge(s, totals[s]) for s in COLORS if totals[s])
        html.append(f'<details class="row"><summary>{escape(group)} · {labels}</summary>'
                    + "".join(row for _, row in rows) + "</details>")
    result = "".join(html) + "</section>"
    if preview:
        result += title_screen.panel(root, records(root / "checklist.md"), evaluate, badge, preview)
        result += quality_review.panel(root, quality, preview)
    if community:
        result += community(root, stale, items, required - counts["Verified"])
    return result
