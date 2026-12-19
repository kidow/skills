"""Read-only checks for a single exported release candidate and its QA report."""
import hashlib
import re
from html import escape
from evidence import read, meaningful, version, assess
import quality_review
import readiness

RUNS = {"core": "Core route and recovery", "device": "Physical device", "package": "Installed package"}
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


def review(root, quality, scope, digest):
    build = version(root)
    current = quality["current"]
    if not meaningful(build) or current.get("build") != build:
        raise ValueError("Set Version in progress.md to the tested quality.json build.")
    if not isinstance(digest, str) or not re.fullmatch("[a-f0-9]{64}", digest) or current.get("sha256") != digest:
        raise ValueError("Record the tested package SHA256 in quality.json current.")
    targets = scope.get("targets", [])
    if not targets:
        raise ValueError("Declare tested targets in delivery.json.")
    body = read(root / "release-checklist.md")
    if [s for s in body.splitlines() if s.startswith("SHA256 ")] != ["SHA256 " + digest]:
        raise ValueError("Update the candidate in release-checklist.md after retesting.")
    path = root / "release-report.md"
    if path.is_symlink() or not path.is_file() or not path.stat().st_size:
        raise ValueError("Missing release-report.md for this candidate.")
    raw = path.read_bytes()
    lines = raw.decode("utf8").splitlines()
    for key, value in (("Build: ", build), ("SHA256 ", digest)):
        if [s for s in lines if s.startswith(key)] != [key + value]:
            raise ValueError("Release report does not identify this build and digest.")
    required = {(target, kind) for target in targets for kind in RUNS}
    observed = {}
    for line in lines:
        if not line.startswith("- Run |"):
            continue
        fields = [s.strip() for s in line.split("|")]
        if len(fields) != 7 or fields[0] != "- Run":
            raise ValueError("Malformed test row in release-report.md.")
        _, target, kind, result, tested_build, tested_digest, note = fields
        key = target, kind
        if key not in required or key in observed:
            raise ValueError(f"Unknown or repeated run for {target} / {kind}.")
        if (result != "Pass" or tested_build != build or tested_digest != digest
                or assess(root, ("Verified", note))[0] != "Verified"):
            raise ValueError(f"Retest {target} / {kind} on this exact package.")
        observed[key] = note
    pending = sorted(required - observed.keys())
    if pending:
        raise ValueError("Missing candidate tests · " + ", ".join(f"{t} / {k}" for t, k in pending))
    report_hash = hashlib.sha256(raw).hexdigest()
    approvals = [s.split("|", 1) for s in body.splitlines() if s.startswith("Owner approved")]
    approved = (len(approvals) == 1 and len(approvals[0]) == 2
                and approvals[0][0].strip() == "Owner approved " + report_hash
                and assess(root, ("Verified", approvals[0][1].strip()))[0] == "Verified")
    return observed, report_hash, approved


def require(root, digest):
    _, report_hash, approved = review(root, quality_review.load(root), readiness.scope_for(root), digest)
    if not approved:
        raise ValueError("Obtain owner approval for this QA report · " + report_hash)


def release_items(root, badge):
    answers = {}
    for line in read(root / "release-checklist.md").splitlines():
        if not line.startswith("- "):
            continue
        key, status, note = (part.strip() for part in line[2:].split("|"))
        if key not in RELEASE or key in answers:
            raise ValueError("Duplicate or unknown release check · " + key)
        answers[key] = assess(root, (status, note))
    rows = []
    count = 0
    for key in RELEASE:
        status, note = answers.get(key, ("Missing", ""))
        if status not in ("Verified", "Needs verification", "Planned", "In progress"):
            status = "Missing"
        count += status == "Verified"
        rows.append(f'<div class="row">{badge(status)} {key}<div>{escape(note)}</div></div>')
    return (f'<details><summary>Release checklist · {count} / {len(RELEASE)} recorded</summary>'
            + "".join(rows) + "</details>")


def panel(root, quality, scope, pending, badge):
    digest = quality["current"].get("sha256")
    header = ('<section id="candidate" style="overflow-wrap:anywhere"><h2>Release candidate</h2>'
              '<p>Local QA records only. Run release-check on the exported artifact. '
              'Publishing requires separate permission.</p>')
    try:
        header += release_items(root, badge)
        observations, report_hash, approved = review(root, quality, scope, digest)
    except (ValueError, OSError) as exc:
        return header + badge("Missing") + " " + escape(str(exc)) + "</section>"
    rows = "".join(f'<div class="row">{escape(target)} · {RUNS[kind]} · {escape(note)}</div>'
                   for (target, kind), note in observations.items())
    decision = "Owner approval recorded" if approved else badge("Missing") + " Awaiting owner approval"
    return (header + f'<p>{escape(quality["current"]["build"])} · {digest}</p>{rows}'
            f'<p>Report SHA256 · {report_hash}</p><p>{decision} · {pending} unresolved game checks</p></section>')
