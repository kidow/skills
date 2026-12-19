"""Derive applicable development checks and local delivery panels from the agreed scope."""
from dataclasses import dataclass
from html import escape
import hashlib
import json

import balance_lab
from evidence import meaningful, version
import content_review


@dataclass
class Review:
    scope: dict
    content: content_review.Review
    balance: balance_lab.Report
    error: str = ""


TASKS = {
    "scope": ("Game systems", "Review the current scope, applicable systems and reasons for omissions."),
    "mechanics": ("Game systems", "Verify the main decision, state transitions, edge cases and recovery in play."),
    "ai": ("Game systems", "Verify AI perception, decision limits, readable failure and recovery."),
    "content": ("Game systems", "Check shipped definitions and dependencies or record the code-only test."),
    "playtest": ("Playtesting", "Record fun, confusion and retry feedback during owner play and the resulting decision."),
    "balance": ("Playtesting", "Compare paired outcomes and failure tails, then check the change in play."),
    "build": ("Publishing", "Reproduce the export, launch cleanly and restore a known good build."),
    "submission": ("Publishing", "Review each channel, listing, supporting evidence, lead times and rollback plan."),
    "acquisition": ("Marketing", "Review audience, playable proof, channel, call to action and evaluation plan."),
    "operations": ("Live operations", "Verify support intake, monitoring, escalation, rollback and patch ownership."),
    "online": ("Live operations", "Test server authority, reconnect, compatibility, load and degraded service."),
    "preservation": ("Live operations", "Rehearse service retirement, player data handling and remaining playability."),
}
SECTIONS = {"Game systems": "systems", "Playtesting": "playtesting", "Publishing": "publishing",
            "Marketing": "marketing", "Live operations": "operations"}


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate delivery.json key")
    return result


def scope_for(root):
    path = root / "delivery.json"
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 100000:
        raise ValueError("Define scope in docs/game/delivery.json.")
    scope = json.loads(path.read_text(encoding="utf8"), object_pairs_hook=unique)
    fields = {"targets", "content", "balance", "public", "online", "ai"}
    if (not isinstance(scope, dict) or not fields.issubset(scope)
            or set(scope) - fields - {"code_reason", "custom"}
            or any(type(scope[key]) is not bool for key in ("public", "online", "ai"))
            or scope["content"] not in ("export", "code") or scope["balance"] not in ("simulation", "play")):
        raise ValueError("Check delivery.json fields and scope choices.")
    if scope["content"] == "code" and not meaningful(scope.get("code_reason")):
        raise ValueError("Explain why a code-only test covers the game in code_reason.")
    targets = scope["targets"]
    if (not isinstance(targets, list) or not targets or any(
            not meaningful(t) or t.strip() != t or any(c in t for c in "|\r\n")
            for t in targets) or len(set(targets)) != len(targets)):
        raise ValueError("List distinct target names in delivery.json.")
    if "custom" in scope and not meaningful(scope["custom"]):
        raise ValueError("Describe the agreed custom loop in delivery.json.")
    return scope


def inspect(root):
    content, lab = content_review.inspect(root), balance_lab.inspect(root)
    try:
        return Review(scope_for(root), content, lab)
    except (ValueError, OSError, RecursionError) as exc:
        return Review({}, content, lab, str(exc))


def fingerprint(scope):
    return hashlib.sha256(json.dumps(scope, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def checked(root, answer, evaluate, digest="", problem=""):
    status, note = answer
    note, _, recorded = note.partition(" @input:")
    status, note = evaluate(root, (status, note))
    if problem:
        return ("Needs verification" if status == "Verified" else "Missing"), problem
    if status == "N/A":
        return "Missing", "Applicable to this scope. Record the result."
    if status == "Verified" and recorded != digest:
        detail = "Review the changed input and update @input." if digest else "Remove obsolete @input after review."
        return "Needs verification", detail
    return status, note


def rows(root, review, quality, extra, evaluate):
    scope, content, lab = review.scope, review.content, review.balance
    build = quality["current"].get("build")
    current = version(root)
    active = {"scope"}
    errors = {}
    digests = {}
    if not scope:
        errors["scope"] = review.error
    else:
        active.update(("mechanics", "content", "playtest", "build"))
        digests["scope"] = fingerprint(scope)
        for key in ("build", "submission", "online"):
            digests[key] = fingerprint(scope["targets"])
        if scope["ai"]:
            active.add("ai")
        if scope["public"]:
            active.update(("submission", "acquisition", "operations"))
        if scope["online"]:
            active.update(("online", "operations", "preservation"))
        if not current or current != build:
            errors["build"] = "Match progress.md Version with quality.json current.build."
        if scope["content"] == "export":
            digests["content"] = content.digest
            if not content.configured or not content.digest or content.problems:
                errors["content"] = "Resolve export checks in Content Explorer."
        elif content.configured:
            errors["content"] = "A configured content export conflicts with code-only scope."
        else:
            digests["content"] = fingerprint(scope["code_reason"])
        if scope["balance"] == "simulation":
            active.add("balance")
        for key, count in (("playtest", lab.observations), ("balance", lab.scenarios)):
            digests[key] = lab.playtest_digest if key == "playtest" else lab.simulation_digest
            if lab.problems or not lab.digest or not count:
                errors[key] = "Check balance.json for " + ("observations." if key == "playtest" else "paired trials.")
            elif lab.build != build and " @sha256:" not in extra.get("delivery." + key, ("", ""))[1]:
                errors[key] = "Recheck the older run or document unaffected inputs with @sha256."
    for name, (group, task) in TASKS.items():
        if name not in active:
            continue
        key = "delivery." + name
        result = checked(root, extra.get(key, ("Missing", "")), evaluate,
                         digests.get(name, ""), errors.get(name, ""))
        yield group, key, task, *result


def custom(root, review, extra, evaluate):
    loop = review.scope.get("custom")
    issue = "" if loop else "Record the agreed custom loop in delivery.json."
    for name, task in (("design", "Explain the repeat decision, state change and end condition."),
                       ("verification", "Test the agreed loop, boundary and recovery in play.")):
        key = "custom." + name
        yield "Genre · custom", key, task, *checked(
            root, extra.get(key, ("Missing", "")), evaluate, fingerprint(loop), issue)


def panel(review, entries, badge):
    scope, lab = review.scope, review.balance
    parts = []
    for group, anchor in SECTIONS.items():
        parts.append(f'<section id="{anchor}" style="overflow-wrap:anywhere"><h2>{group}</h2>')
        if group == "Game systems" and scope:
            summary = " · ".join([", ".join(scope["targets"]), scope["content"], scope["balance"],
                                  "Public" if scope["public"] else "Private",
                                  "Online" if scope["online"] else "Offline",
                                  "Gameplay AI" if scope["ai"] else "No gameplay AI"])
            parts.append(f'<p>{escape(summary)}</p>')
            parts.append(f'<details><summary>Scope and target digests</summary>'
                         f'<p>Scope · {fingerprint(scope)}</p><p>Target · {fingerprint(scope["targets"])}</p>')
            if scope["content"] == "code":
                parts.append(f'<p>{escape(scope["code_reason"])} · Code rationale digest · '
                             f'{fingerprint(scope["code_reason"])}</p>')
            if "custom" in scope:
                parts.append(f'<p>Custom loop · {escape(scope["custom"])} · {fingerprint(scope["custom"])}</p>')
            parts.append("</details>")
        if group == "Playtesting":
            if lab.observations:
                parts.append(f'<details><summary>Playtest digest</summary>{lab.playtest_digest}</details>')
            if lab.scenarios:
                parts.append(f'<details><summary>Simulation digest</summary>{lab.simulation_digest}</details>')
        selected = [row for row in entries if row[0] == group]
        if not selected:
            parts.append("Outside the recorded scope." if scope else "Awaiting scope.")
        for _, key, task, status, note in selected:
            parts.append(f'<div class="row">{badge(status)} <code>{escape(key)}</code> '
                         f'{escape(task)}<div>{escape(note)}</div></div>')
        parts.append("</section>")
    return "".join(parts) + review.content.html + lab.html
