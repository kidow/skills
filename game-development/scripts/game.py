"""Optional local helpers for game-development. No dependencies or network."""
import argparse
import asset_library
import asset_sources
import audio_cues
import game_checks
import candidate
from evidence import meaningful
import discord_community
import hashlib
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path("docs/game")
AUDIT = Path(__file__).resolve().parents[1] / "references/workflow/audit.md"
RELEASE = candidate.RELEASE


def prompts():
    rows = [s[6:] for s in AUDIT.read_text(encoding="utf8").splitlines()
            if s.startswith("- [ ] ")]
    if len(rows) != 39:
        raise ValueError("Audit version changed. Review the template before reuse.")
    return rows


def checklist(title, rows):
    return title + "\n\n" + "".join(
        f"- {item} | Open | PENDING\n" for item in rows)


def init_rules(write):
    rules = Path("AGENTS.md")
    if rules.exists() or rules.is_symlink():
        print("Preserved AGENTS.md. Suggest only missing guidance after review.")
    elif any(p.name not in {".git", ".gitignore", ".gitattributes", ".DS_Store"}
             for p in Path.cwd().iterdir()):
        print("Existing files detected. Suggest AGENTS.md without creating it.")
    elif write:
        template = AUDIT.parents[1] / "templates/game-agent-rules.md"
        body = template.read_text(encoding="utf8")
        with rules.open("x", encoding="utf8") as handle:
            handle.write(body)
        print("Created", rules)
    else:
        print("Would create", rules)


def init(write):
    if ROOT.is_symlink() or ROOT.parent.is_symlink():
        raise ValueError("Use a real local docs/game directory.")
    init_rules(write)
    records = {
        "progress.md": "# Progress\n\n- Project:\n- Genre:\n- Art style:\n- Version:\n- Goal:\n- Stage:\n- Evidence:\n- Last test:\n- Risks:\n- Next:\n",
        "audit.md": checklist("# Project audit", prompts()),
        "checklist.md": "# Development checks\n\nUse dashboard IDs. Format: ID | Status | Evidence or reason\n",
        "release-checklist.md": checklist("# Release evidence\n\nSHA256 PENDING", RELEASE),
    }
    if not (ROOT / "progress.md").exists():
        records["discovery.json"] = '{"phase":"discovery","risks":[]}\n'
        records["design-system.json"] = '{"phase":"temporary","rules":[],"excluded":{}}\n'
        records["showcase.json"] = '{"mode":"pending","components":[]}\n'
        records["multiplayer.json"] = '{"play":"pending"}\n'
        records["spatial-audio.json"] = '{"mode":"pending"}\n'
        records["highlights.json"] = '{"candidates":[],"decision":"","cuts":[]}\n'
        records["algorithms.json"] = '{"systems":[]}\n'
        records["ui-review.json"] = '{"screens":[]}\n'
        records["accessibility.json"] = '{"checks":{}}\n'
        records["maps.json"] = '{"editor_selection":{},"maps":[]}\n'
        records["playtests.json"] = '{"checks":{}}\n'
        records["architecture.json"] = '{"flow":{},"systems":[]}\n'
        records["security.json"] = '{"engine":"","basis":"","features":[],"checks":{}}\n'
    for name, body in records.items():
        path = ROOT / name
        if path.exists() or path.is_symlink():
            print("Preserved", path)
        elif write:
            ROOT.mkdir(parents=True, exist_ok=True)
            with path.open("x", encoding="utf8") as handle:
                handle.write(body)
            print("Created", path)
        else:
            print("Would create", path)


def progress(body):
    print(body)
    fields = {}
    for line in body.splitlines():
        if line.startswith("- ") and ":" in line:
            label, value = line[2:].split(":", 1)
            fields[label.strip()] = value.strip()
    missing = [name for name in ("Goal", "Stage", "Evidence", "Last test", "Next")
               if not any(c.isalnum() for c in fields.get(name, ""))
               or fields[name].upper() in {"PENDING", "TODO", "TBD", "N/A"}]
    if missing:
        raise ValueError("Incomplete handoff: " + ", ".join(missing))
    print("Resume with:", fields["Next"])


def check(body, expected, release=False):
    seen = set()
    pending = set(expected)
    for line in body.splitlines():
        if not line.startswith("- "):
            continue
        item, status, evidence = [s.strip() for s in line[2:].split("|")]
        if item in seen or item not in pending:
            raise ValueError(f"Duplicate or unknown check: {item}")
        seen.add(item)
        allowed = {"Verified"} if release else {"Verified", "N/A"}
        if game_checks.audit_result(ROOT, item, (status, evidence))[0] in allowed:
            pending.remove(item)
    for item in sorted(pending):
        print("Unresolved:", item)
    if pending:
        raise ValueError(f"{len(pending)} checks require attention")
    print("Record complete. Evidence still requires human review.")


def file_digest(path):
    digest = hashlib.sha256()
    with path.open("rb") as artifact:
        for block in iter(lambda: artifact.read(65536), b""):
            digest.update(block)
    return digest.hexdigest()


def candidate_digest(path):
    if path.is_symlink():
        raise ValueError("Use a real artifact, not a symlink.")
    if path.is_file() and path.stat().st_size:
        return file_digest(path)
    if not path.is_dir():
        raise ValueError("Expected a nonempty file or build directory.")
    entries = []
    for child in sorted(path.rglob("*")):
        if child.is_symlink() or not (child.is_file() or child.is_dir()):
            raise ValueError(f"Unsupported build entry: {child}")
        if child.is_file():
            entries.append((child.relative_to(path).as_posix(), file_digest(child)))
    if not entries:
        raise ValueError("Empty build directory.")
    data = json.dumps(sorted(entries), separators=(",", ":")).encode("utf8")
    return hashlib.sha256(data).hexdigest()


def release(path):
    digest = candidate_digest(path)
    line = "SHA256 " + digest
    print(line)
    body = game_checks.read(ROOT / "release-checklist.md")
    if [s for s in body.splitlines() if s.startswith("SHA256 ")] != [line]:
        raise ValueError("Missing or changed candidate digest. Recheck this build.")
    check(game_checks.read(ROOT / "audit.md"), prompts())
    game_checks.require(ROOT)
    review_sync(False)
    check(body, RELEASE, release=True)
    candidate.require(ROOT, digest)
    print("Candidate records match. Upload and publication require separate authorization.")


def local_path(name):
    if not isinstance(name, str) or not name.strip():
        raise ValueError("Expected a project-relative path.")
    path = Path(name)
    if (path.is_absolute() or ".." in path.parts or path == Path(".")
            or any(p.is_symlink() for p in (path, *path.parents))):
        raise ValueError(f"Invalid review path: {name}")
    return path


def review_snapshot(groups, previous=None):
    if not isinstance(groups, dict) or not groups:
        raise ValueError("Specify at least one review family.")
    snapshot = {}
    for family, group in groups.items():
        if not isinstance(group, dict) or not family.strip():
            raise ValueError("Invalid review family.")
        for key in ("references", "sources"):
            if not isinstance(group.get(key), list) or not group[key]:
                raise ValueError(f"Missing {key} for {family}")
        refs = {name: candidate_digest(local_path(name)) for name in group["references"]}
        for name in group["sources"]:
            root = local_path(name)
            if root == ROOT or root in ROOT.parents:
                raise ValueError("Keep the review record outside scanned directories.")
            for path in sorted(root.rglob("*")) if root.is_dir() else [root]:
                if path.is_symlink():
                    raise ValueError(f"Symlink in review source: {path}")
                if not path.is_file():
                    continue
                if path == ROOT / "review.json":
                    raise ValueError("Cannot track the review record itself.")
                key = path.as_posix()
                if key in snapshot:
                    raise ValueError(f"Overlapping review sources: {key}")
                snapshot[key] = dict(family=family, references=refs, sha256=file_digest(path))
    for entry, _, _ in asset_library.load(ROOT, {}, shader_history=previous):
        key = entry["source"]
        field = asset_sources.field(entry)
        if key in snapshot and field:
            snapshot[key][field] = asset_sources.snapshot(ROOT, entry[field])
        if key not in snapshot:
            continue
        if "icon_snapshot" in entry:
            snapshot[key]["icon"] = entry["icon_snapshot"]
        if "shader_snapshot" in entry:
            snapshot[key]["shader"] = entry["shader_snapshot"]
        if "fx_snapshot" in entry:
            snapshot[key]["openfx"] = entry["fx_snapshot"]
        if "sprite_snapshot" in entry:
            snapshot[key]["microsprite"] = entry["sprite_snapshot"]
        if "material_snapshot" in entry:
            snapshot[key]["material"] = entry["material_snapshot"]
        if "sfx" in entry:
            snapshot[key]["sfx"] = audio_cues.snapshot(entry)
        if "voice" not in entry:
            continue
        voice = entry["voice"]
        snapshot[key]["voice"] = audio_cues.snapshot(entry)
        if voice.get("reference"):
            ref = voice["reference"]
            snapshot[key]["references"] = {**snapshot[key]["references"],
                                           ref: candidate_digest(local_path(ref))}
    return snapshot


def reconcile(snapshot, previous):
    result = {}
    for key in sorted(set(snapshot) | set(previous)):
        old = previous.get(key, {})
        if not isinstance(old, dict) or (old and "status" not in old):
            raise ValueError(f"Invalid review row: {key}")
        if key not in snapshot:
            result[key] = {**old, "status": "Removed"}
        elif old.get("snapshot") != snapshot[key] or old.get("status") == "Removed":
            result[key] = {"snapshot": snapshot[key], "status": "Pending", "checks": []}
        else:
            result[key] = dict(old)
    return result


class PendingReview(ValueError):
    pass


def review_sync(write):
    path = local_path((ROOT / "review.json").as_posix())
    data = json.loads(path.read_text(encoding="utf8"))
    if not isinstance(data, dict) or not isinstance(data.get("items", {}), dict):
        raise ValueError("Invalid review record.")
    previous = data.get("items", {})
    items = reconcile(review_snapshot(data.get("families"), previous), previous)
    if not items:
        raise ValueError("No review files found. Check source paths.")
    pending = []
    for key, row in items.items():
        if row["status"] == "Verified":
            proof = row.get("proof", {})
            checks = row.get("checks")
            if (not isinstance(proof, dict) or not proof
                    or not isinstance(checks, list) or not checks
                    or not all(isinstance(c, dict) and meaningful(c.get("rule")) and meaningful(c.get("observed"))
                               and c.get("passed") is True for c in checks)
                    or not all(local_path(p).is_file() and local_path(p).stat().st_size
                               and file_digest(local_path(p)) == digest
                               for p, digest in proof.items())):
                row["status"] = "Pending"
        if row["status"] != "Verified":
            pending.append(key)
            print(row["status"], key)
    if write and data.get("items") != items:
        data["items"] = items
        temp = path.with_suffix(".json.tmp")
        with temp.open("x", encoding="utf8") as stream:
            json.dump(data, stream, indent=2, ensure_ascii=False)
            stream.write("\n")
        temp.replace(path)
    if pending:
        raise PendingReview(f"{len(pending)} items need review.")
    print("Recorded checks and file hashes match. Content requires separate review.")


def assets(path):
    items = json.loads(path.read_text(encoding="utf8"))
    if not isinstance(items, list) or not items:
        raise ValueError("Expected a nonempty list.")
    root = path.resolve().parent
    seen = set()
    for item in items:
        if not isinstance(item, dict):
            raise ValueError("Expected an asset object.")
        key, name = item.get("id"), item.get("path")
        if not isinstance(key, str) or not key.strip() or key in seen:
            raise ValueError(f"Missing or duplicate asset ID: {key}")
        seen.add(key)
        if not isinstance(name, str) or not name or Path(name).is_absolute():
            raise ValueError(f"Expected a relative path for {key}")
        current = root
        for part in Path(name).parts:
            if part == ".." or part not in {p.name for p in current.iterdir()}:
                raise ValueError(f"Missing or mismatched asset: {name}")
            current = current / part
            if not current.resolve().is_relative_to(root):
                raise ValueError(f"Asset outside manifest root: {name}")
        if not current.is_file() or not current.stat().st_size:
            raise ValueError(f"Invalid or empty asset: {name}")
    print(len(seen), "declared assets checked")


def economy(args):
    price, factor, rate, cash = map(Decimal, (args.base, args.factor, args.rate, args.balance))
    if not all(x.is_finite() for x in (price, factor, rate, cash)):
        raise ValueError("Use finite numbers.")
    if price <= 0 or factor < 1 or rate <= 0 or cash < 0 or not 1 <= args.count <= 10000:
        raise ValueError("Require positive price and rate, factor >= 1, balance >= 0, count 1..10000")
    elapsed = Decimal(0)
    print("purchase,price,wait,elapsed,balance,rate")
    for i in range(1, args.count + 1):
        wait = max(Decimal(0), price - cash) / (rate * i)
        elapsed += wait
        cash = max(Decimal(0), cash - price)
        print(i, price, wait, elapsed, cash, rate * (i + 1), sep=",")
        price *= factor


def refresh_dashboard(args, sync=False):
    from project_hub import refresh
    if sync and ((ROOT / "review.json").exists() or (ROOT / "review.json").is_symlink()):
        try:
            review_sync(True)
        except PendingReview as exc:
            print(exc)
        except (OSError, ValueError, RuntimeError) as exc:
            refresh(ROOT, args.visibility, error=True)
            raise ValueError(f"Review sync failed. Snapshot may be stale. {exc}") from exc
    refresh(ROOT, args.visibility, args.open)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="task", required=True)
    init_cli = sub.add_parser("init-project")
    init_cli.add_argument("--write", action="store_true")
    sub.add_parser("check-progress")
    tests = sub.add_parser("test-plan", help="Print a tier, optionally run a reviewed project adapter")
    tests.add_argument("paths", nargs="*")
    tests.add_argument("--all", action="store_true")
    tests.add_argument("--combat", action="store_true")
    tests.add_argument("--runner", type=Path)
    dashboard = sub.add_parser("dashboard")
    for command in (init_cli, dashboard):
        command.add_argument("--open", action="store_true")
        visibility = command.add_mutually_exclusive_group()
        visibility.add_argument("--local-only", dest="visibility", action="store_const", const="private")
        visibility.add_argument("--register", dest="visibility", action="store_const", const="public")
    projects = sub.add_parser("projects")
    projects.add_argument("--open", action="store_true")
    projects.add_argument("--forget", type=Path)
    sub.add_parser("audit-project")
    discord = sub.add_parser("discord-check")
    discord.add_argument("action", choices=discord_community.ACTIONS)
    discord.add_argument("scope")
    sub.add_parser("review-sync").add_argument("--write", action="store_true")
    sub.add_parser("digest").add_argument("path", type=Path)
    sub.add_parser("release-check").add_argument("artifact", type=Path)
    sub.add_parser("validate-assets").add_argument("manifest", type=Path)
    sim = sub.add_parser("simulate-economy")
    for name, default in (("base", "10"), ("factor", "1.15"), ("rate", "1"), ("balance", "0")):
        sim.add_argument("--" + name, default=default)
    sim.add_argument("--count", type=int, default=10)
    args = cli.parse_args()
    if args.task == "init-project":
        init(args.write)
        if args.write:
            refresh_dashboard(args, sync=True)
    elif args.task == "dashboard":
        refresh_dashboard(args, sync=True)
    elif args.task == "projects":
        from project_hub import update, launch
        index = update(args.forget, forget=True)
        if args.open:
            launch(index)
    elif args.task == "test-plan":
        import test_plan
        test_plan.plan(args)
    elif args.task == "check-progress":
        progress((ROOT / "progress.md").read_text(encoding="utf8"))
    elif args.task == "discord-check":
        check(game_checks.read(ROOT / "audit.md"), prompts())
        review_sync(False)
        discord_community.require(ROOT, args.action, args.scope)
    elif args.task == "audit-project":
        check((ROOT / "audit.md").read_text(encoding="utf8"), prompts())
        game_checks.require(ROOT)
    elif args.task == "review-sync":
        try:
            review_sync(args.write)
        except PendingReview:
            if args.write:
                from project_hub import refresh
                refresh(ROOT)
            raise
        if args.write:
            from project_hub import refresh
            refresh(ROOT)
    elif args.task == "digest":
        print(candidate_digest(args.path))
    elif args.task == "release-check":
        release(args.artifact)
    elif args.task == "validate-assets":
        assets(args.manifest)
    else:
        economy(args)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, ArithmeticError, InvalidOperation, RuntimeError) as error:
        raise SystemExit(str(error))
