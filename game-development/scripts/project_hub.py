"""Private offline project index shared across local skill installations."""
from contextlib import contextmanager
from datetime import datetime, timezone
from html import escape
import json
import os
from pathlib import Path
import subprocess
import sys
import time
import webbrowser

from dashboard import generate, publish, shortcut, STYLE, MARKER

INDEX = "<!doctype html>\n<!-- game-development project index v1 -->"
FORMAT = '{"game-development": 1, "projects": '
PRIVATE = "game-development private dashboard v1\n"


def home():
    return Path(os.environ.get("GAME_DEVELOPMENT_HOME") or Path.home() / ".game-development").expanduser().absolute()


@contextmanager
def locked(directory):
    if directory.is_symlink():
        raise ValueError("Refusing linked dashboard home.")
    directory.mkdir(mode=0o700, parents=True, exist_ok=True)
    lock = directory / ".projects.lock"
    for _ in range(100):
        try:
            lock.mkdir()
            break
        except FileExistsError:
            time.sleep(.03)
    else:
        raise ValueError(f"Index busy. Check for an interrupted update at {lock}")
    try:
        yield
    finally:
        lock.rmdir()


def read_projects(path):
    if path.is_symlink():
        raise ValueError("Refusing linked registry.")
    if not path.exists():
        return {}
    raw = path.read_text(encoding="utf8")
    if not raw.startswith(FORMAT):
        raise ValueError("Preserved unrecognized projects.json")
    rows = json.loads(raw)["projects"]
    if not isinstance(rows, dict) or any(
        not Path(key).is_absolute() or not isinstance(row, dict)
        or any(not isinstance(row.get(k), str) for k in ("title", "stage", "genre", "updated", "error"))
        for key, row in rows.items()
    ):
        raise ValueError("Invalid project registry")
    return rows


def page(rows):
    cards = []
    for key, row in sorted(rows.items(), key=lambda item: item[1]["updated"], reverse=True):
        folder = Path(key)
        path = folder / "docs/game/dashboard.html"
        try:
            available = path.is_file() and path.resolve() == path
            if available:
                with path.open("rb") as handle:
                    available = handle.read(len(MARKER)) == MARKER.encode()
        except (OSError, RuntimeError):
            available = False
        action = (f'<a href="{escape(path.as_uri())}">Open dashboard →</a>' if available
                  else '<span class="flag">Unavailable · check project location</span>')
        warning = '<p class="flag">Refresh failed · last snapshot only</p>' if row["error"] else ""
        info = " · ".join(filter(None, [row["genre"], row["stage"]]))
        cards.append(f"""<section><h2>{escape(row['title'])}</h2>
<p>{escape(info)}</p><small>{escape(key)}</small>
<p>Last snapshot · {escape(row['updated'] or 'None')}</p>{warning}{action}</section>""")
    content = "".join(cards) or "<section>No games registered yet.</section>"
    return f"""{INDEX}
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Game projects</title><style>{STYLE}
a{{color:#075b50;font-weight:650}} input{{width:100%;padding:12px;border:1px solid #94a7ac;border-radius:6px}}
</style></head><body><main><header><small>GAME DEVELOPMENT · LOCAL LIBRARY</small>
<h1>Game projects</h1><p>{len(rows)} registered · latest snapshots first</p>
<input type="search" aria-label="Filter games" placeholder="Search by game, genre, stage or path"></header>
<div class="grid">{content}</div><p hidden id="empty">No matching games.</p>
<script>
document.querySelector('input').oninput = function() {{
  const query = this.value.trim().toLowerCase();
  for (const card of document.querySelectorAll('section'))
    card.hidden = !card.textContent.toLowerCase().includes(query);
  document.getElementById('empty').hidden = !!document.querySelector('section:not([hidden])');
}};
</script></main></body></html>"""


def update(project=None, fields=None, failed=False, forget=False):
    directory = home()
    registry = directory / "projects.json"
    index = directory / "index.html"
    with locked(directory):
        if index.is_symlink() or (index.exists() and not index.read_text(encoding="utf8").startswith(INDEX)):
            raise ValueError("Preserved unrelated index.html")
        rows = read_projects(registry)
        if project is not None:
            key = str(project.resolve())
            if forget:
                rows.pop(key, None)
            elif failed:
                row = rows.setdefault(key, dict(title=project.name, genre="", stage="", updated=""))
                row["error"] = "refresh"
            else:
                def value(label):
                    return " · ".join(fields.get(label, []))
                rows[key] = dict(title=value("Project") or project.name, stage=value("Stage") or "Not recorded",
                                 genre=value("Genre"), updated=datetime.now(timezone.utc).isoformat(timespec="microseconds"),
                                 error="")
        publish(registry, FORMAT + json.dumps(rows, ensure_ascii=False, indent=2) + "}\n", FORMAT)
        publish(index, page(rows), INDEX)
    print(index)
    return index


def launch(path):
    if not webbrowser.open(path.resolve().as_uri()):
        raise ValueError(f"Open manually: {path.resolve()}")


def exclude_outputs(project, paths):
    if not any((p / ".git").exists() for p in (project, *project.parents)):
        return
    try:
        def git(*args):
            return subprocess.check_output(["git", "-C", str(project), *args],
                                           text=True, stderr=subprocess.DEVNULL, timeout=5).strip()
        base = Path(git("rev-parse", "--show-toplevel")).resolve()
        exclude = project / git("rev-parse", "--git-path", "info/exclude")
        if exclude.is_symlink() or exclude.parent.is_symlink():
            raise ValueError("Linked Git exclude file")
        lines = exclude.read_text(encoding="utf8").splitlines() if exclude.exists() else []
        needed = []
        for path in paths:
            rel = path.relative_to(base).as_posix()
            if "\n" in rel or "\r" in rel:
                raise ValueError("Unsupported Git path")
            pattern = "/" + "".join("\\" + c if c in "*?[]\\" else c for c in rel)
            if pattern not in lines:
                needed.append(pattern)
        if needed:
            exclude.parent.mkdir(parents=True, exist_ok=True)
            with exclude.open("a", encoding="utf8") as stream:
                stream.write("\n" + "\n".join(needed) + "\n")
        if git("ls-files", "--", *(str(path) for path in paths)):
            print("Dashboard output already tracked. Check staging manually.", file=sys.stderr)
    except (ValueError, OSError, subprocess.SubprocessError) as exc:
        print(f"Check Git exclusions manually: {exc}", file=sys.stderr)


def refresh(root, visibility=None, open_page=False, error=False):
    project = root.resolve().parent.parent
    marker = root / ".dashboard-private"
    if root.is_symlink() or root.parent.is_symlink() or marker.is_symlink():
        raise ValueError("Dashboard requires local paths.")
    if visibility == "private":
        root.mkdir(parents=True, exist_ok=True)
        publish(marker, PRIVATE, PRIVATE)
    elif visibility == "public" and marker.exists():
        if marker.read_text(encoding="utf8") != PRIVATE:
            raise ValueError("Preserved unrelated privacy marker.")
        marker.unlink()
    private = marker.exists()
    if private and (home() / "projects.json").exists():
        update(project, forget=True)
    try:
        fields = generate(root, stale=error)
    except (OSError, ValueError, RuntimeError):
        if not private:
            update(project, failed=True)
        raise
    outputs = [project / "docs/game/dashboard.html"]
    if private:
        outputs.append(project / "docs/game/.dashboard-private")
    try:
        shortcut(root, fields)
        outputs.append(project / "dashboard.html")
    except (OSError, ValueError) as exc:
        print(f"Shortcut unavailable: {exc}", file=sys.stderr)
    exclude_outputs(project, outputs)
    if not private:
        update(project, fields, failed=error)
    if open_page:
        launch(root / "dashboard.html")
