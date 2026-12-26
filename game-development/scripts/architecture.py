"""Read reviewed architecture facts and hash the files each check depends on."""
from collections import defaultdict
from dataclasses import dataclass, field
import hashlib
import json
import math
from pathlib import Path
import re

from evidence import local_file, meaningful, read

FLOW = ("input", "validation", "change", "feedback", "restart")
PATTERNS = {
    "design": "command flyweight observer prototype singleton state",
    "sequencing": "double-buffer game-loop update-method",
    "behavioral": "bytecode subclass-sandbox type-object",
    "decoupling": "component event-queue service-locator",
    "optimization": "data-locality dirty-flag object-pool spatial-partition",
}
CATALOG = {name: group for group, names in PATTERNS.items() for name in names.split()}


def require(ok, message):
    if not ok:
        raise ValueError(message)


def names(values):
    return isinstance(values, list) and all(meaningful(v) for v in values) and len(set(values)) == len(values)


def fields(obj, *keys):
    require(isinstance(obj, dict), "Expected an object")
    for k in keys:
        require(meaningful(obj.get(k)), "Record " + k)


@dataclass
class System:
    item: dict
    files: dict = field(default_factory=dict)
    issues: list = field(default_factory=list)
    valid: bool = False
    stamp: str = ""
    status: str = "Missing"
    note: str = ""


@dataclass
class Report:
    systems: dict = field(default_factory=dict)
    flow: dict = field(default_factory=dict)
    error: str = ""

    def checks(self):
        if self.error:
            yield "Architecture", "architecture.record", "Core flow and data ownership", "Missing", self.error
        for key, row in self.systems.items():
            yield "Architecture", "architecture." + key, "System · " + key, row.status, row.note


def validate(item, ids):
    fields(item, "responsibility")
    require(names(item.get("owns")), "List owned fields or [] for a stateless system")
    for k in ("depends", "algorithms", "assets", "inputs"):
        require(names(item.get(k, [])), "Use unique strings for " + k)
    require(set(item.get("depends", [])) <= ids, "Unknown dependency")
    for k in ("sources", "tests"):
        require(item.get(k) and names(item[k]), "Link actual " + k)
    require(set(item["sources"]).isdisjoint(item["tests"]), "Use separate source and test evidence")
    for k in ("patterns", "events", "measurements"):
        require(isinstance(item.get(k, []), list), "Expected list for " + k)
    patterns = set()
    for p in item.get("patterns", []):
        fields(p, "id", "why", "alternative")
        require(p["id"] in CATALOG and p["id"] not in patterns, "Unknown or duplicate pattern · " + p["id"])
        patterns.add(p["id"])
    if "state" in patterns or "machine" in item:
        machine = item.get("machine")
        fields(machine, "initial", "denied")
        edges = machine.get("edges")
        require(isinstance(edges, list) and edges, "Add allowed transitions")
        transitions = set()
        for edge in edges:
            require(isinstance(edge, list) and len(edge)==3 and all(meaningful(v) for v in edge),
                    "Use [from, trigger, to] for transitions")
            require(tuple(edge[:2]) not in transitions, "Ambiguous state trigger")
            transitions.add(tuple(edge[:2]))
        reached = {machine["initial"]}
        for _ in range(len(edges)):
            size = len(reached)
            reached.update(b for a, _, b in edges if a in reached)
            if size == len(reached):
                break
        require(all(a in reached for a,_,_ in edges), "Unreachable state from initial state")
    events = set()
    for event in item.get("events", []):
        fields(event, "name", "delivery", "cleanup", "duplicate")
        require(event["name"] not in events, "Duplicate event publisher entry")
        events.add(event["name"])
        targets = event.get("to")
        require(names(targets) and targets and set(targets) <= ids, "Check event subscribers")
        require(event["delivery"] in ("immediate","queued"), "Use immediate or queued delivery")
        if event["delivery"] == "queued":
            fields(event, "overflow")
    if "singleton" in patterns or "global" in item:
        fields(item.get("global"), "why", "reset")
    if "object-pool" in patterns:
        fields(item.get("pool"), "reset", "overflow")
    if any(CATALOG[p] == "optimization" for p in patterns):
        require(item.get("measurements"), "Measure the optimization before and after")
    for m in item.get("measurements", []):
        fields(m, "metric", "unit", "scenario")
        require(m.get("goal") in ("min","max"), "Set a min or max target")
        for k in ("before","after","target"):
            n = m.get(k)
            require(type(n) in (int, float) and math.isfinite(n) and n >= 0, "Invalid measurement · " + k)
    decisions = item.get("decisions", {})
    require(isinstance(decisions, dict) and decisions.keys() <= {"saves","authority","rules","cost"},
            "Check affected owner decisions")
    require(type(item.get("multiplayer", False)) is bool, "Use a boolean multiplayer link")


def evidence(root, row, cache):
    for k in ("sources","tests","inputs"):
        for name in row.item.get(k, []):
            if name not in cache:
                path = local_file(root, name)
                parts = Path(name).parts
                if not path or any(p.startswith(".") for p in parts):
                    row.issues.append("Missing or unsafe " + k + " · " + name)
                    continue
                h = hashlib.sha256()
                with path.open("rb") as stream:
                    for block in iter(lambda: stream.read(65536), b""):
                        h.update(block)
                cache[name] = h.hexdigest()
            row.files[name] = cache[name]


def review(report, stale):
    systems = report.systems
    owners = defaultdict(list)
    incoming = defaultdict(list)
    edges = {}
    for k,row in systems.items():
        if not row.valid:
            continue
        for name in row.item["owns"]:
            owners[name.strip().casefold()].append(k)
        edges[k] = row.item.get("depends", [])
        for event in row.item.get("events", []):
            for target in event["to"]:
                incoming[target].append([k,event])
    for name, keys in owners.items():
        if len(keys) > 1:
            for k in keys:
                systems[k].issues.append("Conflicting owners of " + name + " · " + ", ".join(keys))
    connected = {part[0] for part in report.flow.values()}
    adjacent = defaultdict(set)
    for caller, targets in edges.items():
        for target in targets:
            adjacent[caller].add(target)
            adjacent[target].add(caller)
    for target, senders in incoming.items():
        for sender, _ in senders:
            adjacent[sender].add(target)
            adjacent[target].add(sender)
    todo = list(connected)
    while todo:
        for neighbor in adjacent[todo.pop()] - connected:
            connected.add(neighbor)
            todo.append(neighbor)
    for stage, (k, _) in report.flow.items():
        if stage == "change" and not systems[k].item.get("owns"):
            systems[k].issues.append("The change step must name a data owner")
    for k,row in systems.items():
        if row.valid:
            item = row.item
            queue = list(edges[k])
            visited = set()
            while queue:
                dep = queue.pop()
                if dep == k:
                    row.issues.append("Circular dependency · inspect direct calls")
                    break
                if dep not in visited:
                    visited.add(dep)
                    queue.extend(edges.get(dep, []))
            if k not in connected:
                row.issues.append("Connect this system to its caller or the core flow")
            for pattern in item.get("patterns", []):
                if pattern["id"] in ("observer", "event-queue"):
                    relevant = item.get("events", []) + [event for _,event in incoming[k]]
                    if not relevant or (pattern["id"] == "event-queue" and
                                        not any(e["delivery"] == "queued" for e in relevant)):
                        row.issues.append("Record publisher and subscribers · " + pattern["id"])
            for decision, approval in item.get("decisions", {}).items():
                if not meaningful(approval):
                    row.issues.append("Owner decision required · " + decision)
            for m in item.get("measurements", []):
                if not (m["after"] <= m["target"] if m["goal"] == "max" else m["after"] >= m["target"]):
                    row.issues.append("Performance target missed · " + m["metric"])
            if not meaningful(item.get("observed")) or item.get("passed") is not True:
                row.issues.append("Run tests and record actual play results")
        if row.issues:
            row.note = " · ".join(row.issues)
            continue
        trace = {stage:v for stage,v in report.flow.items() if v[0]==k}
        contracts = {dep:[systems[dep].item.get(f) for f in ("responsibility","owns")] for dep in edges[k]}
        payload = [{name:value for name,value in item.items() if name != "reviewed"},
                   row.files, trace, contracts, incoming[k]]
        row.stamp = hashlib.sha256(json.dumps(payload,sort_keys=True).encode()).hexdigest()
        if stale or item.get("reviewed") != row.stamp:
            row.status, row.note = "Needs verification", "Recheck affected code, contracts and tests"
        else:
            row.status, row.note = "Verified", item["observed"]


def inspect(root, stale=False, library=None):
    report = Report()
    try:
        data = json.loads(read(root/"architecture.json") or "{}")
        require(isinstance(data, dict), "Check architecture.json")
        items = data.get("systems")
        require(isinstance(items, list) and items, "Trace one action and its owners in architecture.json")
        for item in items:
            k = item.get("id") if isinstance(item,dict) else None
            require(isinstance(k,str) and re.fullmatch("[a-z][a-z0-9-]{0,63}",k) and k!="record"
                    and k not in report.systems, "Use unique system IDs, excluding record")
            report.systems[k] = System(item)
        ids = report.systems.keys()
        flow = data.get("flow")
        require(isinstance(flow,dict), "Record the core flow")
        for stage in FLOW:
            part = flow.get(stage)
            require(isinstance(part,list) and len(part)==2 and meaningful(part[0])
                    and part[0] in ids and meaningful(part[1]), "Trace [system, action] for " + stage)
            report.flow[stage] = part
        cache = {}
        assets = algorithms = None
        for row in report.systems.values():
            try:
                item = row.item
                validate(item, ids)
                row.valid = True
                evidence(root, row, cache)
                if item.get("assets"):
                    if assets is None:
                        if library is None:
                            import asset_library
                            library = list(asset_library.load(root, stale=stale))
                        assets = {e["source"] for e, _, _ in library}
                    for path in item["assets"]:
                        if path not in assets or not local_file(root,path):
                            row.issues.append("Check Asset Library source · " + path)
                if item.get("algorithms"):
                    if algorithms is None:
                        records = json.loads(read(root/"algorithms.json") or "{}")
                        algorithms = {a["id"] for a in records.get("systems",[]) if isinstance(a,dict)
                                      and isinstance(a.get("id"),str) and a["id"] != "scope"}
                    for name in item["algorithms"]:
                        if name not in algorithms:
                            row.issues.append("Check algorithm · " + name)
                if item.get("multiplayer"):
                    scope = json.loads(read(root/"multiplayer.json") or "{}")
                    require(scope.get("play") in ("local","online","hybrid"), "Check multiplayer scope")
            except (ValueError, OSError, TypeError, AttributeError, KeyError, RecursionError,
                    RuntimeError, OverflowError) as exc:
                row.issues.append(str(exc) or "Check system fields")
        review(report, stale)
        return report
    except (ValueError, OSError, TypeError, KeyError, AttributeError, RecursionError) as exc:
        return Report(error=str(exc) or "Check architecture.json")
