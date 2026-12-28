"""Stage-aware player experience checks shared by the offline page and release checklist."""
from html import escape
import json
import re

import balance_lab
import discovery
import quality_review
from evidence import meaningful, read, version

MARKER = "<!doctype html>\n<!-- game-development playtests v1 -->"
QUESTIONS = {
    "core": ("Core appeal", "prototype",
        "Would the central action still be enjoyable without the surrounding rewards?",
        "Observe an optional repeat before a reward. Preserve intrinsic progression where it defines the game."),
    "discovery": ("Discovery", "prototype",
        "Can a new player discover what to do without help from the developer?",
        "Observe the first intentional action without hints. Distinguish exploration from a dead end."),
    "control": ("Control", "prototype",
        "Does the game respond as the player intended and expected?",
        "Compare intended input, actual result and the cue at a boundary. Check timing in the target build."),
    "choice": ("Choice", "slice",
        "Do changing circumstances give the player reasons to choose differently?",
        "Vary one cost or constraint. What changed the decision?"),
    "failure": ("Failure", "slice",
        "After a setback, can the player explain what happened and what to try next?",
        "Watch recovery. Ask what they expected before suggesting a solution."),
    "mastery": ("Mastery", "slice",
        "What can the player understand or do better through play, beyond character upgrades?",
        "Compare early and later attempts at the same power level."),
    "curiosity": ("Curiosity", "production",
        "What makes the player wonder what might happen next?",
        "Watch for an unprompted experiment, detour or question."),
    "repetition": ("Repetition", "production",
        "Does repeating the loop reveal new pleasures or turn into a chore?",
        "Compare an early and a familiar loop. Check for fatigue, variation or satisfying rhythm."),
    "memory": ("Memory", "production",
        "Which feeling or moment stays with the player after they stop?",
        "Invite unaided recall after play. Compare it with the intended emotion."),
    "volition": ("Volition", "release",
        "When free to stop, does the player choose to continue or return?",
        "Offer a real stopping point. Separate voluntary play from forced retries and reward collection."),
}
PHASES = (*discovery.PHASES, "release")
FIELDS = (("build", "Tested build"), ("source", "Source"), ("scene", "Scene"),
          ("before", "Before"), ("change", "Change"), ("observed", "Observed"),
          ("feedback", "Player account"), ("decision", "Decision"), ("reason", "Reason"),
          ("next", "Next action"), ("reuse", "Reuse basis"))


def load(root):
    path = root / "playtests.json"
    if not path.exists() and not path.is_symlink():
        return {}
    if path.is_symlink() or not path.is_file() or path.stat().st_size > 100000:
        raise ValueError("Use a local playtests.json up to 100 KB")
    data = json.loads(read(path), object_pairs_hook=balance_lab.unique)
    if not isinstance(data, dict) or not isinstance(data.get("checks"), dict):
        raise ValueError("Expected a checks object")
    checks = data["checks"]
    if checks.keys() - QUESTIONS.keys():
        raise ValueError("Unknown question ID in checks")
    return checks


def assess(key, row, phase, build, stale, lab):
    due = QUESTIONS[key][1]
    if not isinstance(row, dict):
        return "Missing", "Expected a question record"
    decision = row.get("decision")
    if decision == "block":
        return "Missing", "Blocked until fixed and retested"
    if decision == "exclude":
        if meaningful(row.get("reason")):
            return "N/A", row["reason"]
        return "Missing", "Explain why this experience does not apply"
    if not row and PHASES.index(phase) < PHASES.index(due):
        return "Later", "Review by " + due.replace("slice", "vertical slice")
    if not row:
        return "Missing", QUESTIONS[key][3]
    if decision not in ("keep", "minor", "fixed"):
        return "Missing", "Resolve the finding and record the decision"
    required = ["scene", "build", "observed", "reason"]
    if decision == "minor":
        required.append("next")
    if decision == "fixed":
        required.extend(["before", "change"])
    source = row.get("source")
    if source in ("owner", "tester"):
        required.append("feedback")
    elif source != "runtime" or key != "control":
        return "Missing", "Collect an owner or tester account"
    missing = [field for field in required if not meaningful(row.get(field))]
    if missing:
        return "Missing", "Record " + ", ".join(missing)
    if "session" in row and (not lab.observations or row["session"] != lab.playtest_digest
                             or row["build"] != lab.build):
        return "Needs verification", "Reconcile the linked Playtest Insights session"
    if stale or not meaningful(build):
        return "Needs verification", "Confirm the current build"
    if row["build"] != build and (row.get("reviewed_for") != build or not meaningful(row.get("reuse"))):
        return "Needs verification", "Retest or explain unchanged behavior on " + build
    return "Verified", row["reason"]


def inspect(root, stale=False, plan=None, quality=None, lab=None, release=False):
    try:
        if quality is None:
            quality = quality_review.load(root)
        if plan is None:
            plan = discovery.load(root)
        current = quality["current"]
        build = version(root) or current.get("build", "")
        if not isinstance(build, str):
            build = ""
        phase = plan["phase"] if plan else "release"
        if release or re.fullmatch("[0-9a-fA-F]{64}", str(current.get("sha256", ""))):
            phase = "release"
        checks = load(root)
        error = ""
    except (OSError, ValueError, RecursionError) as exc:
        phase, build, checks, error = "release", "", {}, "Check playtest inputs · " + str(exc)
    lab = lab or balance_lab.inspect(root)
    rows = []
    for key, (_, _, question, _) in QUESTIONS.items():
        record = checks.get(key, {})
        status, note = ("Missing", error) if error else assess(key, record, phase, build, stale, lab)
        rows.append(("Playtests", "play." + key, question, status, note))
    return phase, build, checks, rows, lab


def render(report, style, badge):
    phase, build, checks, rows, lab = report
    due = sum(r[3] not in ("N/A", "Later") for r in rows)
    done = sum(r[3] == "Verified" for r in rows)
    pending = [r for r in rows if r[3] not in ("Verified", "Later", "N/A")]
    parts = [f"""{MARKER}
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Playtests</title><style>{style}
#questions section:target {{outline:3px solid #146bad}}
#questions {{grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))}}
dl {{display:grid;grid-template-columns:auto 1fr;gap:5px 18px;margin:12px 0 0}}
dt {{color:#506575}} dd {{margin:0}} .observations {{margin-top:16px}}
</style></head><body><main>
<nav><a href="dashboard.html#checklist">← Checklist</a><a href="#sessions">Observed sessions</a>
<a href="dashboard.html#playtest-evidence">Playtest evidence</a></nav>
<header><small>{escape(phase.title())} · {escape(build or 'Build unknown')}</small>
<h1>Playtests</h1><p>{done} of {due} current checks verified · {len(pending)} open</p>
<p>Coverage measures evidence. The owner decides whether the core experience works.</p></header>"""]
    if phase == "discovery":
        parts.append("<p>Predict the core appeal, a meaningful choice and the feeling players will remember. Test these in play.</p>")
    if pending:
        parts.append('<nav aria-label="Open checks">' + "".join(
            f'<a href="#{k}">{QUESTIONS[k[5:]][0]}</a>' for _, k, *_ in pending) + '</nav>')
    parts.append('<div id="questions" class="grid">')
    for i, (_, anchor, question, status, note) in enumerate(rows, 1):
        key = anchor[5:]
        label, due_at, _, hint = QUESTIONS[key]
        row = checks.get(key)
        parts.append(f'<section id="{anchor}"><small>{i:02} · {label} · {due_at.title()}</small>'
                     f'<h2>{escape(question)}</h2>{badge(status)}<p>{escape(note)}</p>')
        if isinstance(row, dict) and row:
            parts.append("<dl>" + "".join(
                f"<dt>{title}</dt><dd>{escape(row[field])}</dd>" for field, title in FIELDS
                if isinstance(row.get(field), str) and row[field] and row[field] != note) + "</dl>")
        if hint != note:
            parts.append(f"<details><summary>How to test</summary>{escape(hint)}</details>")
        parts.append("</section>")
    parts.append('</div><section class="observations" id="sessions"><h2>Observed sessions</h2>')
    if lab.observations:
        parts.append(f"<small>{escape(lab.build)} · Playtest Insights</small>" + lab.observed_html
                     + f"<details><summary>Session digest</summary>{lab.playtest_digest}</details>")
    else:
        parts.append("<p>" + escape(" ".join(lab.problems) or "No human sessions recorded in balance.json.") + "</p>")
    return "".join(parts) + "</section></main></body></html>"
