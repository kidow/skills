"""Offline multiplayer scope and test records shared by the dashboard and release gates."""
from dataclasses import dataclass, field
import hashlib
import json
import math
import re

from evidence import local_file, meaningful, read, version
import readiness

MODES = {
    "pvp": "Swap sides and check contest fairness and information visibility.",
    "cooperative": "Verify meaningful contributions and recovery after a partner drops.",
    "asymmetric": "Compare both roles, counterplay, rotation and idle time.",
    "party": "Test newcomer onboarding, quick rematch and a changing roster.",
    "hide-and-seek": "Compare concealment, reveal and spectator information across graphics settings.",
    "extraction": "Check contested loot, departure and one settlement per eligible seat.",
    "survival": "Rejoin after death or resource loss and verify world persistence.",
    "team-based": "Exercise uneven rosters, team-only information and backfill policy.",
    "local-multiplayer": "Reassign devices and check seat focus, privacy, pause and saves.",
}
PLANS = {
    "rules": "Roles, decisions and win or loss conditions",
    "flow": "Session flow, departure and rematch",
    "communication": "Who can communicate and the non-voice path",
    "architecture": "Authority, transport and host loss",
    "replication": "Shared vs private state, update rate and corrections",
    "operations": "Capacity, expected costs and fallback",
    "steam_plan": "Steamworks coverage, remaining gaps and cost comparison",
}
NETWORK = {
    "join": "Join, ready, reject incompatible clients and cancel.",
    "sync": "Compare independent clients under delay, loss and concurrent actions.",
    "recovery": "Interrupt, restore or safely close and settle exactly once.",
    "network": "Measure round trip, loss and bandwidth under target load.",
}
METRICS = {"rtt_ms": "RTT (ms)", "loss_pct": "Loss (%)", "kbps": "Traffic (kbps)",
           "tick_ms": "Tick (ms)", "recovery_s": "Recovery (s)"}


@dataclass
class Report:
    scope: dict = field(default_factory=dict)
    rows: list = field(default_factory=list)
    runs: list = field(default_factory=list)

    def add(self, key, task, status, note):
        self.rows.append(("Multiplayer", "mp." + key, task, status, note))

    @property
    def human_pending(self):
        return any(key == "mp.human" and status != "Verified" for _, key, _, status, _ in self.rows)


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Duplicate multiplayer field")
    return dict(pairs)


def load(path, default):
    if not path.exists() and not path.is_symlink():
        return default
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"Expected a local file for {path.name}")
    if path.stat().st_size > 100000:
        raise ValueError("Keep the current multiplayer summary below 100 KB")
    return json.loads(read(path), object_pairs_hook=unique)


def valid_list(values, choices):
    return (isinstance(values, list) and bool(values)
            and all(isinstance(v, str) and v in choices for v in values)
            and len(set(values)) == len(values))


def requirements(scope):
    play = scope.get("play")
    online = play in ("online", "hybrid")
    local = play in ("local", "hybrid")
    if not online and not local:
        raise ValueError("Choose solo, local, online or hybrid play")
    seats = scope.get("players")
    if (not isinstance(seats, list) or len(seats) != 2 or any(type(n) is not int for n in seats)
            or not 2 <= seats[0] <= seats[1]):
        raise ValueError("Set players to the minimum and maximum multiplayer seats")
    modes = scope.get("modes")
    if not valid_list(modes, MODES) or ("local-multiplayer" in modes) != local:
        raise ValueError("List distinct mode IDs and include local-multiplayer exactly for local or hybrid play")
    if (scope.get("voice") not in ("off", "party", "team", "proximity", "radio", "custom")
            or any(type(scope.get(k)) is not bool for k in ("spectators", "steam"))):
        raise ValueError("Specify voice, spectators and steam")
    if online and scope.get("entry") not in ("private", "browser", "queue", "direct"):
        raise ValueError("Choose private, browser, queue or direct entry")
    if not online and (scope.get("entry") or scope["voice"] != "off"):
        raise ValueError("For local play omit online entry and set network voice off")
    plans = ["rules", "flow", "communication"]
    tests = {"human": "Confirm the core experience with real people playing together.",
             "balance": "Compare outcomes, player contributions and exits at supported group sizes."}
    tests.update(("mode." + m, MODES[m]) for m in modes)
    if online:
        plans += ["architecture", "replication", "operations"]
        tests.update(NETWORK)
        if scope["entry"] == "queue":
            tests["queue"] = "Exercise low population, assignment, cancellation and backfill."
        if scope["entry"] in ("browser", "queue") or scope["voice"] != "off":
            tests["safety"] = "Verify applicable mute, block, removal and report paths."
        if scope["voice"] != "off":
            tests["voice"] = "Check channel limits, denied microphone, mute, rejoin and alternatives."
        tests["release-online"] = "Exercise the current package on separate connected devices."
    if scope["steam"]:
        plans.append("steam_plan")
        tests["steam"] = "Check the selected Steam features in the packaged platform build."
        if "voice" in tests and {"cooperative", "party"}.intersection(modes):
            tests["voice"] = "Verify Steam Voice or approved alternative, audience limits, mute and microphone-free pings."
    if scope["spectators"]:
        tests["spectator"] = "Test elimination, restricted views and role transitions."
    if local:
        tests["release-local"] = "Verify real local inputs on the installed candidate."
    return plans, tests


def validate_run(run, tests, seats):
    if not isinstance(run, dict) or not valid_list(run.get("covers"), tests):
        raise ValueError("Give each test a list of applicable check IDs")
    if (type(run.get("passed")) is not bool or any(type(run.get(k)) is not int for k in ("players", "humans"))
            or not seats[0] <= run["players"] <= seats[1] or not 0 <= run["humans"] <= run["players"]
            or run.get("setup") not in ("simulation", "processes", "devices", "couch")
            or not all(meaningful(run.get(k)) for k in ("observed", "build"))):
        raise ValueError("Check test build, setup, player and human counts, passed flag and observation")
    metrics = run.get("metrics", {})
    if not isinstance(metrics, dict):
        raise ValueError("Expected a metrics object")
    for key, v in metrics.items():
        if (key not in METRICS or type(v) not in (int, float) or not math.isfinite(v)
                or v < 0 or (key == "loss_pct" and v > 100)):
            raise ValueError("Invalid network measurement")
    outcomes = run.get("outcomes", [])
    if not isinstance(outcomes, list):
        raise ValueError("Expected a list of aggregate role outcomes")
    seen = set()
    for row in outcomes:
        if (not isinstance(row, dict) or not meaningful(row.get("role")) or row["role"] in seen
                or any(type(row.get(k)) is not int for k in ("starts", "wins", "exits"))
                or row["starts"] < 1 or not 0 <= row["wins"] <= row["starts"]
                or not 0 <= row["exits"] <= row["starts"]):
            raise ValueError("Check unique role labels, starts, wins and early exits")
        seen.add(row["role"])


def proof_hash(root, run):
    name = run.get("evidence")
    if name is None:
        return ""
    path = local_file(root, name) if isinstance(name, str) else None
    if not path:
        return None
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for part in iter(lambda: stream.read(65536), b""):
            digest.update(part)
    return digest.hexdigest()


def result(key, run, stamp, proof, scope, build, package):
    if not run["passed"]:
        return "Missing", "Failed · " + run["observed"]
    if proof is None:
        return "Needs verification", "Restore or replace missing local evidence."
    setup = run["setup"]
    if ((scope["play"] == "online" and setup == "couch") or
            (scope["play"] == "local" and setup not in ("couch", "simulation"))):
        return "Missing", "Test the selected play setup."
    if key == "human":
        if (setup == "simulation" or run["humans"] < 2 or not meaningful(run.get("feedback"))):
            return "Missing", "Play together with at least two humans and record feedback."
    if key == "mode.local-multiplayer" and setup != "couch":
        return "Missing", "Exercise real local seats."
    if key in NETWORK or key in ("voice", "queue", "release-online"):
        if setup not in ("devices", "processes"):
            return "Missing", "Use independent clients."
    if key == "network" and not {"rtt_ms", "loss_pct", "kbps"}.issubset(run.get("metrics", {})):
        return "Missing", "Record RTT, loss and bandwidth."
    if key == "network" and not meaningful(run.get("conditions")):
        return "Missing", "Describe the measured load and connection conditions."
    if key == "balance" and not meaningful(run.get("balance")):
        return "Missing", "Summarize player counts, outcomes by role and dropouts."
    if key.startswith("release-"):
        required = "devices" if key == "release-online" else "couch"
        if (not package or run.get("sha256") != package or not build or run["build"] != build
                or setup != required or not proof):
            return "Needs verification", f"Retest current package with {required} and local evidence."
    if stamp != run.get("reviewed"):
        return "Needs verification", "Review changed test inputs or evidence."
    return "Verified", run["observed"]


def review_stamp(scope, run, proof):
    # Administrative cost changes do not invalidate a social playtest.
    relevant = {"play", "modes", "players", "rules"}
    for key in run["covers"]:
        if key in ("human", "voice", "safety", "spectator") or key.startswith("mode."):
            relevant.update(("communication", "voice", "spectators"))
        if key in NETWORK or key in ("queue", "steam", "voice", "spectator", "safety"):
            relevant.update(("architecture", "replication", "entry", "flow", "steam"))
        if key == "steam":
            relevant.add("steam_plan")
        if key.startswith("release-"):
            relevant.update(scope)
    return readiness.fingerprint([{k: scope.get(k) for k in relevant},
                                  {k: v for k, v in run.items() if k != "reviewed"}, proof])


def inspect(root):
    try:
        data = load(root / "multiplayer.json", None)
        if data is None and not (root / "multiplayer.json").exists():
            if (root / "multiplayer-tests.json").exists():
                raise ValueError("Restore the multiplayer scope for the recorded tests")
            return Report()
        if not isinstance(data, dict):
            raise ValueError("Expected a multiplayer scope object")
        report = Report(data)
        if data.get("play") == "solo":
            if not meaningful(data.get("reason")) or set(data) != {"play", "reason"}:
                raise ValueError("Explain the solo scope and remove conflicting fields")
            if load(root / "multiplayer-tests.json", []) != []:
                raise ValueError("Reconcile the solo decision with existing multiplayer runs")
            report.add("scope", "Shared play", "N/A", data["reason"])
            return report
        plans, tests = requirements(data)
        online = data["play"] != "local"
        issue = ""
        if online:
            try:
                if not readiness.scope_for(root)["online"]:
                    issue = "Networked play requires online in delivery.json."
            except ValueError:
                issue = "Confirm online delivery scope."
        report.add("scope", "Select play modes and group size", "Missing" if issue else "Verified",
                   issue or ", ".join(data["modes"]))
        for key in plans:
            ok = meaningful(data.get(key))
            report.add(key, PLANS[key], "Verified" if ok else "Missing", data[key] if ok else "Record the decision.")
        quality = load(root / "quality.json", {})
        current = quality.get("current") if isinstance(quality, dict) else None
        package = current.get("sha256") if isinstance(current, dict) else None
        build = version(root)
        if (not isinstance(package, str) or not re.fullmatch("[0-9a-f]{64}", package)
                or current.get("build") != build):
            package = ""
        runs = load(root / "multiplayer-tests.json", [])
        if not isinstance(runs, list):
            raise ValueError("Expected an array of current test summaries")
        outcomes = {}
        for run in runs:
            validate_run(run, tests, data["players"])
            proof = proof_hash(root, run)
            stamp = review_stamp(data, run, proof)
            report.runs.append((run, stamp))
            for key in run["covers"]:
                if key in outcomes:
                    raise ValueError("Keep one current result per check ID")
                outcomes[key] = result(key, run, stamp, proof, data, build, package)
        for key, title in tests.items():
            default = ("Later", "Recheck the packaged candidate.") if key.startswith("release-") and not package else ("Missing", "No result yet.")
            status, note = outcomes.get(key, default)
            report.add(key, title, status, note)
        return report
    except (ValueError, OSError, OverflowError, RecursionError, RuntimeError) as exc:
        report = Report()
        report.add("scope", "Review multiplayer records", "Missing", str(exc))
        return report
