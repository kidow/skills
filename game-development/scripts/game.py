"""Optional local helpers for game-development. No dependencies or network."""
import argparse
import hashlib
import json
from decimal import Decimal, InvalidOperation
from pathlib import Path

ROOT = Path("docs/game")
AUDIT = Path(__file__).resolve().parents[1] / "references/workflow/audit.md"
RELEASE = [
    "Reproducible build and version",
    "Clean install and upgrade on supported targets",
    "Critical paths and persistence",
    "Performance and accessibility",
    "No unresolved release blockers",
    "Rights, ratings and disclosures",
    "Channel requirements and listing",
    "Recovery rehearsal and support owner",
]


def prompts():
    rows = [s[6:] for s in AUDIT.read_text(encoding="utf8").splitlines()
            if s.startswith("- [ ] ")]
    if len(rows) != 32:
        raise ValueError("Audit version changed. Review the template before reuse.")
    return rows


def checklist(title, rows):
    return title + "\n\n" + "".join(
        f"- {item} | Open | PENDING\n" for item in rows)


def init(write):
    if ROOT.is_symlink() or ROOT.parent.is_symlink():
        raise ValueError("Use a real local docs/game directory.")
    records = {
        "progress.md": "# Progress\n\n- Goal:\n- Stage:\n- Evidence:\n- Last test:\n- Risks:\n- Next:\n",
        "audit.md": checklist("# Project audit", prompts()),
        "release-checklist.md": checklist("# Release evidence\n\nSHA256 PENDING", RELEASE),
    }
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
        if status in allowed and evidence.upper() not in {"", "PENDING", "TODO", "TBD"}:
            pending.remove(item)
    for item in sorted(pending):
        print("Unresolved:", item)
    if pending:
        raise ValueError(f"{len(pending)} checks require attention")
    print("Record complete. Evidence still requires human review.")


def release(path):
    if not path.is_file() or path.stat().st_size == 0:
        raise ValueError("Expected a nonempty candidate file.")
    digest = hashlib.sha256()
    with path.open("rb") as artifact:
        for block in iter(lambda: artifact.read(65536), b""):
            digest.update(block)
    line = "SHA256 " + digest.hexdigest()
    print(line)
    body = (ROOT / "release-checklist.md").read_text(encoding="utf8")
    if [s for s in body.splitlines() if s.startswith("SHA256 ")] != [line]:
        raise ValueError("Missing or changed candidate digest. Recheck this build.")
    check(body, RELEASE, release=True)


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


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    sub = cli.add_subparsers(dest="task", required=True)
    sub.add_parser("init-project").add_argument("--write", action="store_true")
    sub.add_parser("check-progress")
    sub.add_parser("audit-project")
    sub.add_parser("release-check").add_argument("artifact", type=Path)
    sub.add_parser("validate-assets").add_argument("manifest", type=Path)
    sim = sub.add_parser("simulate-economy")
    for name, default in (("base", "10"), ("factor", "1.15"), ("rate", "1"), ("balance", "0")):
        sim.add_argument("--" + name, default=default)
    sim.add_argument("--count", type=int, default=10)
    args = cli.parse_args()
    if args.task == "init-project":
        init(args.write)
    elif args.task == "check-progress":
        print((ROOT / "progress.md").read_text(encoding="utf8"))
    elif args.task == "audit-project":
        check((ROOT / "audit.md").read_text(encoding="utf8"), prompts())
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
