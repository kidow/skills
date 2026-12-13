"""One artist per directory. Python 3.9+, standard library."""
import argparse
import hashlib
import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(".")
MARK = ROOT / "artist.md"
LOG = ROOT / "history.jsonl"
FIELDS = {
    "artist": ["Direction"],
    "track": ["Song", "Credits", "Rights", "QC"],
    "release": ["Plan", "Metadata", "Distributor", "Date", "Package"],
}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def ident(value):
    require(re.fullmatch(r"[a-z0-9][a-z0-9_-]*", value), "Use a lowercase ASCII ID")
    return value


def doc(kind, key):
    return MARK if kind == "artist" else ROOT / (kind + "s") / (ident(key) + ".md")


def create(kind, key, title):
    require(title.strip() and len(title.splitlines()) == 1, "Supply a title")
    with doc(kind, key).open("x", encoding="utf8") as f:
        print("#", title, file=f)
        if kind == "release":
            print("Tracks:", file=f)
        for name in FIELDS[kind]:
            print(name + ":", file=f)
        print("\n## Notes", file=f)


def field(path, name):
    lines = path.read_text(encoding="utf8").split("## Notes", 1)[0].splitlines()
    values = [s[len(name)+1:].strip() for s in lines if s.startswith(name + ":")]
    require(len(values) == 1, f"{path}: expected one {name} field")
    return values[0]


def digest(path):
    h = hashlib.sha256()
    with path.open("rb") as f:
        for block in iter(lambda: f.read(65536), b""):
            h.update(block)
    return h.hexdigest()


def media(name):
    path = Path(name)
    base = Path("media")
    require(not base.is_symlink() and not path.is_absolute()
            and base.resolve() in path.resolve().parents and path.is_file()
            and path.stat().st_size, "Expected nonempty project media: " + name)
    return path


def history():
    if LOG.exists():
        for line in LOG.read_text(encoding="utf8").splitlines():
            yield json.loads(line)


def record(**data):
    with LOG.open("a", encoding="utf8") as f:
        print(json.dumps(dict(time=datetime.now(timezone.utc).isoformat(), **data),
                         ensure_ascii=False), file=f)


def latest(stage, key):
    return next((e for e in reversed(list(history()))
                 if e["stage"] == stage and e["key"] == key), {})


def tracks(key):
    ids = field(doc("release", key), "Tracks").split()
    require(ids and len(set(ids)) == len(ids), "Supply unique ordered Tracks")
    for item in ids:
        require(doc("track", item).is_file(), "Missing track " + item)
    return ids


def checked(path, names):
    return [f"{path}: missing {n}" for n in names
            if field(path, n).lower() in ("", "-", "?", "todo", "tbd", "pending")]


def snapshot(stage, key):
    if stage == "artist":
        require(key == "artist", "Use artist as ID")
        return field(MARK, "Direction")
    if stage == "plan":
        return [field(doc("release", key), "Plan"), tracks(key)]
    if stage in ("demo", "master", "cover"):
        version = latest("file-" + stage, key)
        require(version, f"{key}: missing {stage}")
        require(digest(media(version["file"])) == version["sha"], "Changed " + version["file"])
        if stage == "master":
            require(valid("demo", key) and version["demo"] == latest("demo", key),
                    "Approve demo and register its master")
        return version
    errors = problems(key)
    require(not errors, "\n".join(errors))
    return [digest(MARK), digest(doc("release", key)), latest("artist", "artist"),
            latest("plan", key), latest("cover", key),
            [[digest(doc("track", t)), latest("master", t)] for t in tracks(key)]]


def valid(stage, key):
    try:
        return latest(stage, key).get("revision") == snapshot(stage, key)
    except (ValueError, OSError):
        return False


def problems(key):
    result = checked(MARK, FIELDS["artist"]) + checked(doc("release", key), FIELDS["release"])
    pairs = [("artist", "artist"), ("plan", key), ("cover", key)]
    for t in tracks(key):
        result.extend(checked(doc("track", t), FIELDS["track"]))
        pairs.extend([("demo", t), ("master", t)])
    for stage, item in pairs:
        if not valid(stage, item):
            result.append(f"{item}: missing or stale {stage} approval")
    return result


def run(args):
    command = args.command
    if command == "init":
        require(not any(ROOT.iterdir()), "Initialize in an empty directory")
        for folder in ("tracks", "releases", "media", "private"):
            Path(folder).mkdir()
        Path(".gitignore").write_text("/media/\n/private/\n.env*\n", encoding="utf8")
        create("artist", "", args.title)
        return
    require(MARK.is_file(), "Run from artist root")
    if command in ("track", "release"):
        create(command, args.id, args.title)
    elif command == "status":
        used = set()
        for p in sorted(Path("releases").glob("*.md")):
            try:
                used.update(tracks(p.stem))
                print(p.stem, "approved for handoff" if valid("final", p.stem)
                      else ", ".join(problems(p.stem)) or "needs final review")
            except (ValueError, OSError) as e:
                print(p.stem, e)
        print("Unassigned:", *sorted(p.stem for p in Path("tracks").glob("*.md")
                                     if p.stem not in used))
    elif command == "check":
        require(valid("final", args.id), "\n".join(problems(args.id)) or "Needs final review")
        print("Records current. Owner handles submission.")
    else:
        stage, key = args.stage, ident(args.id)
        require(args.note.strip(), "Supply evidence")
        if command == "version":
            kind = "release" if stage == "cover" else "track"
            require(doc(kind, key).is_file(), "Unknown " + kind)
            path = media(args.file)
            require(all(not e.get("file") or Path(e["file"]).resolve() != path.resolve()
                        for e in history()), "Use a fresh version path")
            if stage == "master":
                require(valid("demo", key), "Approve demo first")
            record(stage="file-" + stage, key=key, file=str(path), sha=digest(path),
                   note=args.note, demo=latest("demo", key) if stage == "master" else None)
        else:
            revision = snapshot(stage, key)
            if stage in ("plan", "artist"):
                require(not checked(doc(stage if stage == "artist" else "release", key),
                                    ["Direction" if stage == "artist" else "Plan"]), "Missing brief")
            record(stage=stage, key=key, revision=revision, note=args.note)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    for name in ("init", "track", "release", "version", "approve", "status", "check"):
        cmd = sub.add_parser(name)
        if name in ("version", "approve"):
            stages = ["demo", "master", "cover"]
            cmd.add_argument("stage", choices=stages + (["artist", "plan", "final"] if name == "approve" else []))
        if name not in ("init", "status"):
            cmd.add_argument("id")
        if name in ("track", "release", "init"):
            cmd.add_argument("title")
        if name == "version":
            cmd.add_argument("file")
        if name in ("version", "approve"):
            cmd.add_argument("note")
    try:
        run(parser.parse_args())
    except (OSError, ValueError, KeyError, TypeError) as e:
        parser.error(str(e))


if __name__ == "__main__":
    main()
