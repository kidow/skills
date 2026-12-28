"""Offline paired simulations and separate observed playtest summaries."""
import argparse
import hashlib
import json
import random
from dataclasses import dataclass, field
from html import escape
from pathlib import Path
from evidence import meaningful


@dataclass
class Report:
    configured: bool = False
    build: str = ""
    html: str = ""
    digest: str = ""
    playtest_digest: str = ""
    simulation_digest: str = ""
    problems: list = field(default_factory=list)
    scenarios: int = 0
    observations: int = 0
    observed_html: str = ""


def schema(record, required, optional=()):
    if (not isinstance(record, dict) or set(required) - record.keys()
            or record.keys() - set(required) - set(optional)):
        raise ValueError("Expected fields " + ", ".join(required))


def number(n, low=0, high=10**12):
    if type(n) is not int or not low <= n <= high:
        raise ValueError(f"Expected integer between {low} and {high}")
    return n


def label(s):
    if not meaningful(s) or len(s) > 400:
        raise ValueError("Expected a short nonempty text field")
    s.encode("utf-8")
    return escape(s.strip())


# Each sample consumes one shared draw per step. No variant-dependent RNG calls.
def encounter(p, draws):
    enemy, player = p["enemy_hp"], p["player_hp"]
    for turn, draw in enumerate(draws, 1):
        if draw < p["hit_bp"]:
            enemy -= p["damage"]
        if enemy <= 0:
            return "complete", turn
        player -= p["retaliation"]
        if player <= 0:
            return "lost", turn
    return "unfinished", None


def drops(p, draws):
    found = streak = 0
    for attempt, draw in enumerate(draws, 1):
        streak += 1
        if draw < p["chance_bp"] or streak == p["guarantee"]:
            found += 1
            streak = 0
        if found >= p["target"]:
            return "complete", attempt
    return "unfinished", None


def income(p, draws):
    # One active second per step. Credit the offline interval exactly once.
    cash = p["cash"] + min(p["away"], p["cap"]) * p["rate"]
    rate, cost, owned = p["rate"], p["price"], 0
    for second, draw in enumerate(draws, 1):
        cash += rate + (p["bonus"] if draw < p["bonus_bp"] else 0)
        if cash >= cost:
            cash -= cost
            owned += 1
            if owned >= p["target"]:
                return "complete", second
            rate += p["gain"]
            cost = (cost * p["growth_bp"] + 9999) // 10000
    return "unfinished", None


MODELS = {
    "encounter": (encounter, "turns", "player_hp enemy_hp damage hit_bp retaliation"),
    "drops": (drops, "attempts", "chance_bp target guarantee"),
    "income": (income, "active seconds", "cash rate away cap price gain growth_bp bonus bonus_bp target"),
}


def validate(kind, params):
    schema(params, MODELS[kind][2].split())
    for key, value in params.items():
        if key == "growth_bp":
            number(value, 10000, 100000)
        elif key.endswith("_bp"):
            number(value, 0, 10000)
        else:
            number(value, int(key in {"enemy_hp", "player_hp", "price", "target"}))


def simulate(scenario, seed, trials, horizon):
    kind = scenario["kind"]
    if not isinstance(kind, str) or kind not in MODELS:
        raise ValueError("Expected encounter, drops or income")
    fn, unit, _ = MODELS[kind]
    base, change = scenario["baseline"], scenario["change"]
    validate(kind, base)
    if not isinstance(change, dict) or len(change) != 1:
        raise ValueError("Change one parameter per scenario")
    candidate = {**base, **change}
    validate(kind, candidate)
    if candidate == base:
        raise ValueError("Baseline and candidate are identical")
    result = [{"complete": [], "lost": 0, "unfinished": 0} for _ in range(2)]
    for i in range(trials):
        rng = random.Random(seed + i)
        draws = [rng.randrange(10000) for _ in range(horizon)]
        for bucket, params in zip(result, (base, candidate)):
            outcome, end = fn(params, draws)
            if outcome == "complete":
                bucket[outcome].append(end)
            else:
                bucket[outcome] += 1
    return result, unit


def distribution(name, bucket, total, unit):
    times = sorted(bucket["complete"])
    done = len(times)
    details = "No completions"
    if times:
        # Nearest-rank quantiles, restricted to completed trials.
        median = times[(done - 1) // 2]
        p90 = times[(9 * done - 1) // 10]
        details = f'Median {median} · P90 {p90} · range {times[0]}–{times[-1]} {unit}'
    return (f'<div><b>{name}</b> · {done}/{total} completed ({done/total:.1%})'
            f'<progress aria-label="{name} completion" value="{done}" max="{total}"></progress>'
            f'Lost {bucket["lost"]} · Unfinished {bucket["unfinished"]}<p>{details}</p></div>')


def external_model(row):
    schema(row, ["name", "command", "seed", "trials", "horizon", "baseline", "candidate", "evidence"])
    return (f'<div class="row"><h3>{label(row["name"])} · Imported simulation</h3>'
            f'<p>{number(row["trials"], 1)} pairs · seed {number(row["seed"])}'
            f' · limit {label(row["horizon"])}</p>'
            f'Baseline · {label(row["baseline"])}<br>Candidate · {label(row["candidate"])}'
            f'<p>Reproduce · <code>{label(row["command"])}</code></p>'
            f'Evidence · {label(row["evidence"])} · Reported only, command not executed here</div>')


def render(data):
    schema(data, ["build"], ["seed", "trials", "horizon", "scenarios", "models", "observations"])
    scenarios = data.get("scenarios", [])
    models = data.get("models", [])
    observations = data.get("observations", [])
    groups = (scenarios, models, observations)
    if not all(isinstance(group, list) for group in groups) or not any(groups):
        raise ValueError("Supply scenarios, models or observations")
    build = label(data["build"])
    cards, sessions = [], []
    if scenarios:
        seed = number(data.get("seed"))
        trials = number(data.get("trials"), 1, 10000)
        horizon = number(data.get("horizon"), 1, 10000)
        if len(scenarios) > 50 or len(scenarios) * trials * horizon > 1000000:
            raise ValueError("Keep at most 50 scenarios and one million paired steps per dashboard")
        names = set()
        for row in scenarios:
            schema(row, ["name", "kind", "baseline", "change"])
            name = label(row["name"])
            if name in names:
                raise ValueError("Repeated scenario name")
            names.add(name)
            (before, after), unit = simulate(row, seed, trials, horizon)
            key, value = next(iter(row["change"].items()))
            difference = len(after["complete"]) - len(before["complete"])
            cards.append(f'<div class="row"><h3>{name} · {row["kind"]}</h3>'
                         f'<p>Seed {seed} · limit {horizon} {unit} · {key} {row["baseline"][key]} → {value}</p>'
                         + distribution("Baseline", before, trials, unit)
                         + distribution("Candidate", after, trials, unit)
                         + f'Completion change {100*difference/trials:+.1f} percentage points</div>')
    cards.extend(external_model(row) for row in models)
    for row in observations:
        schema(row, ["task", "sessions", "completed", "retried", "fun", "confusion", "retry", "next"])
        count = number(row["sessions"], 1)
        done = number(row["completed"], 0, count)
        retried = number(row["retried"], 0, count)
        sessions.append(f'<div class="row"><b>{label(row["task"])}</b> · Completed {done}/{count}'
                        f' · Voluntary retries {retried}/{count}<p>Fun · {label(row["fun"])}<br>'
                        f'Confusion · {label(row["confusion"])}<br>Retry · {label(row["retry"])}</p>'
                        f'Next test · {label(row["next"])}</div>')
    return Report(configured=True, build=data["build"].strip(), scenarios=len(cards), observations=len(sessions),
                  observed_html="".join(sessions),
                  html=panels("".join(cards), "".join(sessions), build))


def panels(simulated, observed, build=""):
    stamp = f" · {build}" if build else ""
    return (f'<section id="balance-lab"><h2>Balance Lab{stamp}</h2>'
            '<small>Simulated outcomes · timing statistics cover completed trials only</small>'
            f'{simulated or "<p>No simulation configured</p>"}</section>'
            f'<section id="playtest-insights"><h2>Playtest Insights{stamp}</h2>'
            '<small>Observed sessions · counts cannot establish enjoyment · <a href="playtests.html">Playtests</a></small>'
            f'{observed or "<p>No observed sessions recorded</p>"}</section>')


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("Duplicate JSON key")
    return obj


def inspect(root):
    path = root / "balance.json"
    try:
        if path.is_symlink():
            raise ValueError("Use a project-local balance.json without symlinks")
        if not path.exists():
            return Report(html=panels("", ""))
        if not path.is_file() or path.stat().st_size > 100000:
            raise ValueError("Use a regular balance.json up to 100 KB")
        data = json.loads(path.read_text(encoding="utf8"), object_pairs_hook=unique)
        report = render(data)
        def digest(values):
            encoded = json.dumps(values, sort_keys=True, separators=(",", ":")).encode()
            return hashlib.sha256(encoded).hexdigest()

        report.digest = digest(data)
        report.playtest_digest = digest({k: data[k] for k in ("build", "observations") if k in data})
        report.simulation_digest = digest({k: v for k, v in data.items() if k != "observations"})
        return report
    except (OSError, ValueError, RecursionError) as exc:
        message = "Check balance.json · " + str(exc)
        error = f'<p class="flag">{escape(message)}</p>'
        return Report(configured=True, html=panels(error, error), problems=[message])


if __name__ == "__main__":
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("root", type=Path, nargs="?", default=Path("docs/game"))
    report = inspect(cli.parse_args().root)
    if report.problems or not report.configured:
        raise SystemExit(", ".join(report.problems) or "No balance.json configured")
    print(f"{report.scenarios} scenarios, {report.observations} observed groups")
    if report.observations:
        print("Playtest", report.playtest_digest)
    if report.scenarios:
        print("Simulation", report.simulation_digest)
