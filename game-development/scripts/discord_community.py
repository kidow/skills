"""Optional offline Discord review. Never contacts Discord or grants permission."""
import json
import re
from html import escape

import game_checks

TASKS = {
    "plan": "Purpose, audience, staffing and channel plan",
    "access": "Test member, tester and staff permissions",
    "safety": "Rules, moderation, reporting and escalation",
    "support": "Test bug intake and feedback triage",
    "onboarding": "Check onboarding, language and accessible help",
    "updates": "Review announcements and translations",
    "links": "Check invitations, storefront and in-game links",
    "operations": "Assign support, moderation and incident coverage",
}
ACTIONS = {
    "private": ("Private setup", ("plan",)),
    "invite": ("Invitations", ("plan", "access", "safety", "support", "onboarding")),
    "public": ("Public launch", tuple(TASKS)),
    "post": ("Publication", ("plan", "access", "updates")),
    "integration": ("External integration", ("plan", "access", "safety")),
}
PHASES = ("undecided", "deferred", "excluded", "planning", "private", "testing", "public", "archived")
METRICS = {"bugs": "Open bugs", "feedback": "Untriaged feedback", "drafts": "Draft announcements",
           "published": "Published announcements"}


def label(value):
    return (isinstance(value, str) and 0 < len(value) <= 64
            and re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", value)
            and value.upper() not in {"TODO", "TBD", "NONE", "PENDING", "NA"})


def load(root):
    path = root / "discord.json"
    data = json.loads(game_checks.read(path)) if path.exists() or path.is_symlink() else {}
    if not isinstance(data, dict) or data.get("phase", "undecided") not in PHASES:
        raise ValueError("Invalid Discord phase")
    for field, allowed in (("checks", TASKS), ("approvals", ACTIONS), ("metrics", METRICS)):
        values = data.setdefault(field, {})
        if not isinstance(values, dict) or set(values) - set(allowed):
            raise ValueError("Invalid Discord " + field)
    for key in ("plan", "reason", "as_of"):
        if key in data and not label(data[key]):
            raise ValueError("Use local labels for Discord " + key)
    for key, row in data["checks"].items():
        if not isinstance(row, dict) or row.get("status") not in game_checks.COLORS:
            raise ValueError("Invalid Discord check: " + key)
        if "evidence" in row and not label(row["evidence"]):
            raise ValueError("Use a local evidence label")
    for row in data["approvals"].values():
        if not isinstance(row, dict) or not all(label(row.get(k)) for k in ("plan", "scope", "decision")):
            raise ValueError("Use local Discord plan, scope and decision labels")
    if any(type(n) is not int or n < 0 for n in data["metrics"].values()):
        raise ValueError("Invalid Discord counts")
    return data


def checks(data):
    for key, task in TASKS.items():
        row = data["checks"].get(key, {})
        status = row.get("status", "Missing")
        if status in ("Verified", "N/A") and not row.get("evidence"):
            status = "Missing"
        if status == "N/A" and key not in ("updates", "links"):
            status = "Missing"
        if status == "Verified" and (not data.get("plan") or row.get("plan") != data["plan"]):
            status = "Needs verification"
        yield key, task, status, row.get("evidence", "")


def block(data, action, scope):
    phase = data.get("phase", "undecided")
    if phase not in ("planning", "private", "testing", "public"):
        return "No active Discord plan"
    if action != "private" and phase == "planning":
        return "Verify private setup first"
    if action == "private" and phase != "planning":
        return "Private setup is not pending"
    pending = [key for key, _, status, _ in checks(data)
               if key in ACTIONS[action][1] and status != "Verified"]
    if pending:
        return "Verify " + ", ".join(pending)
    approval = data["approvals"].get(action, {})
    if (not label(scope) or approval.get("scope") != scope or approval.get("plan") != data.get("plan")
            or approval.get("used", False) is not False):
        return "Separate owner approval required for this plan and scope"
    return ""


def require(root, action, scope):
    game_checks.require(root)
    reason = block(load(root), action, scope)
    if reason:
        raise ValueError(reason)
    print("Local records match. Verify the owner's actual instruction before acting. No Discord action performed.")


def panel(root, stale, items, pending):
    html = ['<section id="discord"><h2>Discord community</h2>',
            '<small>Optional · Local records only · Independent of game release</small>']
    try:
        data = load(root)
        assets = sum(not isinstance(row, dict) or row.get("status") != "Verified" for row in items.values())
        phase = data.get("phase", "undecided")
        html.append(f'<p>Phase · {phase} · Plan · {escape(data.get("plan", "Unset"))}</p>')
        locked = stale or pending or assets or not items
        if locked:
            html.append(f'<p class="flag">Locked · {pending} game checks open · {assets} asset reviews open. '
                        'A current verified asset review is required.</p>')
        elif phase in ("undecided", "planning"):
            html.append("<p>Game checks complete. Verify the build and request explicit owner approval.</p>")
        if phase in ("deferred", "excluded", "archived"):
            html.append("Decision · " + escape(data.get("reason", "Missing reason")))
        else:
            html.append('<details><summary>Discord checklist</summary>')
            for key, task, status, evidence in checks(data):
                html.append(f'<div class="row">{game_checks.badge(status)} <code>{key}</code> '
                            f'{task} · {escape(evidence)}</div>')
            html.append("</details><details><summary>Separate approvals</summary>")
            for key, (name, _) in ACTIONS.items():
                approval = data["approvals"].get(key, {})
                message = "Locked" if locked else block(data, key, approval.get("scope"))
                html.append(f'<div class="row">{name} · {escape(message or "Recorded, verify before acting")}</div>')
            html.append("</details>")
        if data["metrics"]:
            html.append("<p>Snapshot · " + escape(data.get("as_of", "Undated")) + "</p>")
            html.append(" · ".join(f"{METRICS[k]} {n}" for k, n in data["metrics"].items()))
    except (ValueError, OSError):
        html.append('<p class="flag">Locked · Check the local Discord and review records.</p>')
    return "".join(html) + "</section>"
