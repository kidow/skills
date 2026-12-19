"""Read project-local exports for static review. Never execute project code."""
from collections import defaultdict
from dataclasses import dataclass
import hashlib
from html import escape
import json
from pathlib import Path


@dataclass
class Review:
    html: str
    problems: list
    digest: str
    configured: bool


def _unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError("Duplicate JSON field")
        result[key] = value
    return result


def _text(value):
    return isinstance(value, str) and bool(value.strip()) and value == value.strip()


def _strings(record, key):
    values = record.get(key, [])
    if not isinstance(values, list) or not all(_text(v) for v in values):
        raise ValueError(f"Expected a list of nonempty strings for {key}")
    return values


def _local(base, name):
    if (not _text(name) or any(c in name for c in (":", "\\", "\x00"))
            or any(not part or part.startswith(".") for part in name.split("/"))):
        raise ValueError("Use local project paths without hidden or parent directories")
    path = base / name
    if path.resolve() != path or path.is_symlink():
        raise ValueError("Symlink in content path")
    return path


def _hash(path):
    if not path.is_file() or not path.stat().st_size:
        raise ValueError("Missing or empty content file")
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda: stream.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def _walk(base, directory):
    if not directory.is_dir():
        raise ValueError("Missing asset directory")
    for path in sorted(directory.iterdir()):
        if path.name.startswith("."):
            continue
        if path.is_symlink():
            raise ValueError("Symlink in scanned asset directory")
        if path.is_dir():
            yield from _walk(base, path)
        elif path.is_file():
            yield path.relative_to(base).as_posix()


def _validate(base, config, read, hashes, records, unused, problems):
    if not isinstance(config, dict) or set(config) - {
            "exports", "expected", "entries", "locales", "asset_roots", "sources"}:
        raise ValueError("Invalid content.json configuration")
    for name in _strings(config, "exports"):
        rows = read(name)
        if not isinstance(rows, list):
            raise ValueError(f"Expected a JSON list in {name}")
        for row in rows:
            if not isinstance(row, dict) or not all(_text(row.get(k)) for k in ("id", "kind")):
                raise ValueError(f"Missing id or kind in {name}")
            key = row["id"]
            if key in records:
                problems.append(f"Duplicate ID · {key}")
                continue
            record = {"kind": row["kind"], "source": name,
                      "name": row.get("name") if _text(row.get("name")) else ""}
            for field in ("refs", "assets", "keys", "next"):
                record[field] = _strings(row, field)
            record["route"] = "next" in row
            records[key] = record
    if not records:
        raise ValueError("No exported content records")
    for key in sorted(set(_strings(config, "expected")) - set(records)):
        problems.append(f"Expected ID absent · {key}")

    sources = config.get("sources", {})
    locales = config.get("locales", {})
    if not isinstance(sources, dict) or not isinstance(locales, dict):
        raise ValueError("Expected source and locale mappings")
    if not locales and any(row["keys"] for row in records.values()):
        problems.append("Set locale files for exported string keys")
    for name, expected in sources.items():
        hashes[name] = _hash(_local(base, name))
        if hashes[name] != expected:
            problems.append(f"Source changed since export · {name}")
    for locale, name in locales.items():
        catalog = read(name)
        if not _text(locale) or not isinstance(catalog, dict):
            raise ValueError("Expected a flat string catalogue per locale")
        for key, row in records.items():
            for token in row["keys"]:
                if not isinstance(catalog.get(token), str) or not catalog[token].strip():
                    problems.append(f"Missing translation · {locale} · {token} · {key}")

    assets = set()
    routes = set()
    for key, row in records.items():
        assets.update(row["assets"])
        if row["route"]:
            routes.add(key)
        routes.update(row["next"])
        for target in row["refs"] + row["next"]:
            if target not in records:
                problems.append(f"Missing dependency · {key} → {target}")
    for name in sorted(assets):
        try:
            hashes[name] = _hash(_local(base, name))
        except ValueError:
            problems.append(f"Missing, empty or unsafe asset · {name}")
    for directory in _strings(config, "asset_roots"):
        unused.update(_walk(base, _local(base, directory)))
    unused.difference_update(assets)

    pending = list(_strings(config, "entries"))
    if routes and not pending:
        problems.append("Set entry IDs for exported routes")
    for key in sorted(set(pending) - set(records)):
        problems.append(f"Unknown entry · {key}")
    visited = set()
    while pending:
        key = pending.pop()
        if key in records and key not in visited:
            visited.add(key)
            pending.extend(records[key]["next"])
    for key in sorted(routes.intersection(records) - visited):
        problems.append(f"Unreachable route · {key}")


def _html(records, unused, problems, digest):
    grouped = defaultdict(list)
    inbound = defaultdict(set)
    for key, row in records.items():
        for target in row["refs"] + row["next"]:
            inbound[target].add(key)
        grouped[row["kind"]].append(key)
    parts = ['<h3>Project Health</h3>',
             f'<p>{len(records)} definitions · {len(problems)} blockers · {len(unused)} possibly unused files</p>']
    for message in problems:
        parts.append(f'<div class="flag">{escape(message)}</div>')
    if unused:
        parts.append("<details><summary>Check dynamic uses before removing files</summary>"
                     + "".join(f"<div>{escape(path)}</div>" for path in sorted(unused)) + "</details>")
    parts.append(f'<small>Content digest · {digest}</small><h3>Game Systems</h3>')
    parts.append(escape(", ".join(sorted(grouped.get("system", [])))) or "No systems exported")
    parts.append("<h3>Content Explorer · Dependency Map</h3>")
    for kind, keys in sorted(grouped.items()):
        parts.append(f'<details class="row"><summary>{escape(kind)} ({len(keys)})</summary>')
        for key in sorted(keys):
            row = records[key]
            parts.append(f'<div class="row"><b>{escape(key)}</b> {escape(row["name"])}'
                         f'<div>Defined in · {escape(row["source"])}</div>')
            for label, values in (("Uses", row["refs"]), ("Used by", sorted(inbound[key])),
                                  ("Routes to", row["next"]), ("Assets", row["assets"]),
                                  ("Strings", row["keys"])):
                if values:
                    parts.append(f'<div>{label} · {escape(", ".join(values))}</div>')
            parts.append("</div>")
        parts.append("</details>")
    return "".join(parts)


def inspect(root):
    """root is docs/game. A digest identifies inputs, never a successful runtime test."""
    root = Path(root)
    base = root.parent.parent.resolve()
    config_path = root / "content.json"
    header = '<section id="content-review"><h2>Game data</h2>'
    if not config_path.exists() and not config_path.is_symlink():
        return Review(header + "No content export configured</section>", [], "", False)
    hashes, records, unused, problems = {}, {}, set(), []

    def read(name):
        path = _local(base, name)
        if not path.is_file():
            raise ValueError(f"Missing content file · {name}")
        raw = path.read_bytes()
        hashes[name] = hashlib.sha256(raw).hexdigest()
        data = json.loads(raw.decode("utf8"), object_pairs_hook=_unique)
        json.dumps(data, ensure_ascii=False, allow_nan=False).encode("utf8")
        return data

    try:
        if root.is_symlink() or root.parent.is_symlink():
            raise ValueError("Symlink in content directory")
        config = read(config_path.relative_to(root.parent.parent).as_posix())
        _validate(base, config, read, hashes, records, unused, problems)
    except (OSError, RuntimeError, UnicodeError):
        problems.append("Cannot safely read content inputs")
    except ValueError as error:
        problems.append(str(error))
    # Files outside the dependency graph are advisory until their use is established.
    payload = json.dumps(hashes, sort_keys=True).encode("utf8")
    digest = hashlib.sha256(payload).hexdigest()
    return Review(header + _html(records, unused, problems, digest) + "</section>", problems, digest, True)
